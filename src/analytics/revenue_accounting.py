"""SaaS revenue accounting: MRR bridge, GRR, NRR and growth accounting."""
from __future__ import annotations
import pandas as pd

POSITIVE={'new','expansion','reactivation'}
NEGATIVE={'contraction','churn'}

def normalize_movements(df: pd.DataFrame) -> pd.DataFrame:
    x=df.copy();x['month']=pd.to_datetime(x['month']).dt.to_period('M').astype(str)
    x['movement_type']=x['movement_type'].str.lower().str.strip()
    sign=x['movement_type'].map(lambda t:-1 if t in NEGATIVE else 1)
    x['signed_amount']=x['amount'].abs()*sign
    return x


def mrr_bridge(df: pd.DataFrame) -> pd.DataFrame:
    x=normalize_movements(df)
    p=x.pivot_table(index='month',columns='movement_type',values='amount',aggfunc='sum',fill_value=0).reset_index()
    for c in ['new','expansion','reactivation','contraction','churn']:
        if c not in p: p[c]=0.0
    p['net_change']=p['new']+p['expansion']+p['reactivation']-p['contraction']-p['churn']
    return p


def retention_rates(beginning_mrr, expansion, reactivation, contraction, churn):
    if beginning_mrr <= 0: return {'grr':None,'nrr':None}
    grr=(beginning_mrr-contraction-churn)/beginning_mrr
    nrr=(beginning_mrr+expansion+reactivation-contraction-churn)/beginning_mrr
    return {'grr':grr,'nrr':nrr}


def quick_ratio(new, expansion, reactivation, contraction, churn):
    denominator=contraction+churn
    return (new+expansion+reactivation)/denominator if denominator else None


def growth_accounting(df: pd.DataFrame) -> pd.DataFrame:
    p=mrr_bridge(df)
    p['growth_in']=p['new']+p['expansion']+p['reactivation']
    p['growth_out']=p['contraction']+p['churn']
    p['quick_ratio']=p.apply(lambda r:quick_ratio(r['new'],r['expansion'],r['reactivation'],r['contraction'],r['churn']),axis=1)
    return p
