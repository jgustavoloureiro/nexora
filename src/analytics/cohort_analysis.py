"""Cohort retention helpers that avoid mixing recent and mature customers."""
from __future__ import annotations
import pandas as pd

def logo_retention(accounts: pd.DataFrame, cohort_col='start_month', churn_col='churn_month') -> pd.DataFrame:
    x=accounts.copy();x[cohort_col]=pd.to_datetime(x[cohort_col]).dt.to_period('M');x[churn_col]=pd.to_datetime(x[churn_col],errors='coerce').dt.to_period('M')
    rows=[]
    for cohort,g in x.groupby(cohort_col):
        for age in range(0,25):
            alive=((g[churn_col].isna())|((g[churn_col]-cohort).apply(lambda p:p.n if pd.notna(p) else 999)>age)).mean()
            rows.append({'cohort':str(cohort),'age_month':age,'logo_retention':float(alive),'n':len(g)})
    return pd.DataFrame(rows)


def revenue_retention(subscription_snapshots: pd.DataFrame) -> pd.DataFrame:
    x=subscription_snapshots.copy();x['month']=pd.to_datetime(x['month']).dt.to_period('M');x['start_month']=pd.to_datetime(x['start_month']).dt.to_period('M')
    base=x[x['month']==x['start_month']][['account_id','start_month','mrr']].rename(columns={'mrr':'base_mrr'})
    y=x.merge(base,on=['account_id','start_month'],how='left');y['age_month']=(y['month']-y['start_month']).apply(lambda p:p.n)
    out=(y.groupby(['start_month','age_month'],as_index=False).agg(mrr=('mrr','sum'),base_mrr=('base_mrr','sum')))
    out['revenue_retention']=out['mrr']/out['base_mrr']
    return out
