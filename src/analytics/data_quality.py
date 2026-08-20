"""Data-quality gates used before any Business Operations conclusion.

The module returns machine-readable checks so the executive layer can expose not only
metrics, but also whether the underlying evidence is trustworthy enough for a decision.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
import pandas as pd

@dataclass
class Check:
    name: str
    score: float
    status: str
    details: str


def _status(score: float) -> str:
    return 'OK' if score >= .95 else ('ATTENTION' if score >= .85 else 'FAIL')


def completeness(df: pd.DataFrame, columns: list[str], name='completeness') -> Check:
    if df.empty or not columns:
        return Check(name, 0.0, 'FAIL', 'empty dataset or no columns')
    score=float(1-df[columns].isna().mean().mean())
    return Check(name,score,_status(score),f'{len(columns)} critical columns evaluated')


def uniqueness(df: pd.DataFrame, key: str) -> Check:
    if df.empty or key not in df:
        return Check(f'uniqueness:{key}',0.0,'FAIL','key unavailable')
    score=float(df[key].nunique(dropna=True)/max(len(df),1))
    return Check(f'uniqueness:{key}',score,_status(score),f'{df[key].duplicated().sum()} duplicated rows')


def date_consistency(df: pd.DataFrame, start_col: str, end_col: str) -> Check:
    x=df[[start_col,end_col]].copy()
    x[start_col]=pd.to_datetime(x[start_col],errors='coerce');x[end_col]=pd.to_datetime(x[end_col],errors='coerce')
    valid=(x[end_col].isna())|(x[start_col].isna())|(x[end_col]>=x[start_col])
    score=float(valid.mean()) if len(valid) else 0.0
    return Check(f'date_order:{start_col}->{end_col}',score,_status(score),f'{(~valid).sum()} chronology violations')


def reconcile_mrr(snapshot: pd.DataFrame, movements: pd.DataFrame, tolerance=1.0) -> Check:
    """Validate ending MRR = beginning + new + expansion + reactivation - contraction - churn."""
    m=movements.groupby('month',as_index=False)['amount'].sum().rename(columns={'amount':'net_movement'})
    s=snapshot[['month','mrr']].copy().sort_values('month');s['prior_mrr']=s['mrr'].shift(1)
    x=s.merge(m,on='month',how='left').fillna({'net_movement':0});x=x[x.prior_mrr.notna()]
    diff=(x.prior_mrr+x.net_movement-x.mrr).abs();score=float((diff<=tolerance).mean()) if len(diff) else 0.0
    return Check('mrr_reconciliation',score,_status(score),f'max absolute difference={diff.max() if len(diff) else 0:.2f}')


def run_suite(df: pd.DataFrame, critical_columns: list[str], key: str) -> pd.DataFrame:
    checks=[completeness(df,critical_columns),uniqueness(df,key)]
    return pd.DataFrame([asdict(c) for c in checks])
