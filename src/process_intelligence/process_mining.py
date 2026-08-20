"""Lightweight process-mining metrics for the synthetic Nexora event log."""
from __future__ import annotations
import pandas as pd


def variants(events: pd.DataFrame) -> pd.DataFrame:
    req={"case_id","activity","timestamp"}
    missing=req-set(events.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    df=events.copy()
    df["timestamp"]=pd.to_datetime(df["timestamp"])
    paths=(df.sort_values(["case_id","timestamp"])
             .groupby("case_id")["activity"]
             .agg(lambda x:" → ".join(x)))
    out=paths.value_counts().rename_axis("variant").reset_index(name="cases")
    out["share"]=out["cases"]/out["cases"].sum()
    return out


def conformance_rate(actual_paths: pd.Series, happy_path: str) -> float:
    if len(actual_paths)==0:
        return 0.0
    return float((actual_paths == happy_path).mean())


def rework_loops(events: pd.DataFrame) -> pd.DataFrame:
    """Cases with repeated activities, a practical proxy for rework loops."""
    counts=events.groupby(["case_id","activity"]).size().rename("n").reset_index()
    repeated=counts[counts["n"]>1]
    return repeated.sort_values(["n","case_id"],ascending=[False,True])


def touchless_rate(events: pd.DataFrame, manual_flag_col: str="is_manual") -> float:
    if manual_flag_col not in events:
        raise ValueError(f"missing column: {manual_flag_col}")
    by_case=events.groupby("case_id")[manual_flag_col].max()
    return float((by_case==0).mean())
