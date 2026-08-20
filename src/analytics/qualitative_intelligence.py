"""Structured qualitative evidence utilities for Nexora's synthetic VoC layer."""
from __future__ import annotations
import pandas as pd


def theme_incidence(evidence: pd.DataFrame) -> pd.DataFrame:
    out=(evidence.groupby("theme")
         .agg(evidence_count=("account_id","size"), accounts=("account_id","nunique"))
         .reset_index())
    out["share"]=out["evidence_count"]/out["evidence_count"].sum()
    return out.sort_values("evidence_count",ascending=False)


def theme_churn_risk(evidence: pd.DataFrame, accounts: pd.DataFrame) -> pd.DataFrame:
    tagged=evidence[["account_id","theme"]].drop_duplicates().merge(
        accounts[["account_id","churned"]], on="account_id", how="left")
    base=accounts["churned"].mean()
    out=tagged.groupby("theme")["churned"].mean().rename("theme_churn_rate").reset_index()
    out["risk_ratio"]=out["theme_churn_rate"]/base if base else 0.0
    return out.sort_values("risk_ratio",ascending=False)
