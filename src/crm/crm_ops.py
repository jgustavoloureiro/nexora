"""CRM operations metrics for a Salesforce-like opportunity model."""
from __future__ import annotations
import pandas as pd

def pipeline_health(opps: pd.DataFrame, aged_days=30) -> pd.DataFrame:
    x=opps.copy();open_mask=~x['status'].isin(['Closed Won','Closed Lost']);x=x[open_mask]
    x['aged_mrr']=x['amount_mrr'].where(x['days_in_stage']>aged_days,0)
    return (x.groupby(['segment','source','stage'],as_index=False)
            .agg(opportunities=('opportunity_id','nunique'),pipeline_mrr=('amount_mrr','sum'),aged_pipeline_mrr=('aged_mrr','sum'),avg_days=('days_in_stage','mean')))

def channel_win_rate(opps: pd.DataFrame) -> pd.DataFrame:
    closed=opps[opps['status'].isin(['Closed Won','Closed Lost'])].copy();closed['won']=(closed.status=='Closed Won').astype(int)
    return (closed.groupby('source',as_index=False).agg(opportunities=('opportunity_id','size'),won=('won','sum'),mrr=('amount_mrr','sum')).assign(win_rate=lambda d:d.won/d.opportunities))

def owner_productivity(opps: pd.DataFrame) -> pd.DataFrame:
    x=opps.copy();x['won_mrr']=x['amount_mrr'].where(x['status']=='Closed Won',0)
    return (x.groupby('owner',as_index=False).agg(opportunities=('opportunity_id','nunique'),won_mrr=('won_mrr','sum'),avg_aging=('days_in_stage','mean')))

def loss_reason_mix(opps: pd.DataFrame) -> pd.DataFrame:
    x=opps[opps.status=='Closed Lost'];return x.groupby('loss_reason',as_index=False).size().sort_values('size',ascending=False)
