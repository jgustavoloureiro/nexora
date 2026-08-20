"""Pipeline and forecast quality helpers for the synthetic Nexora case."""
from __future__ import annotations
import pandas as pd


def stage_aging(opportunities: pd.DataFrame, as_of: str | pd.Timestamp) -> pd.DataFrame:
    df = opportunities.copy()
    as_of = pd.Timestamp(as_of)
    df["stage_entered_at"] = pd.to_datetime(df["stage_entered_at"])
    df["stage_age_days"] = (as_of - df["stage_entered_at"]).dt.days.clip(lower=0)
    return df


def weighted_pipeline(opportunities: pd.DataFrame) -> float:
    """Expected pipeline value using calibrated probability, not CRM stage defaults."""
    return float((opportunities["amount"] * opportunities["calibrated_probability"]).sum())


def forecast_accuracy(commit: float, actual: float) -> float:
    if commit == 0:
        return 0.0
    return max(0.0, 1 - abs(actual - commit) / abs(commit))


def pipeline_velocity(opportunities: pd.DataFrame) -> float:
    """Win-rate × avg deal size × open opportunities / average sales cycle."""
    if opportunities.empty:
        return 0.0
    wins = opportunities["is_won"].astype(bool)
    win_rate = wins.mean()
    avg_deal = opportunities.loc[wins, "amount"].mean() if wins.any() else opportunities["amount"].mean()
    avg_cycle = opportunities["cycle_days"].replace(0, pd.NA).dropna().mean()
    return float(win_rate * avg_deal * len(opportunities) / avg_cycle) if avg_cycle else 0.0
