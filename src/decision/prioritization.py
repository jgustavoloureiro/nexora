"""Multi-criteria prioritization for a Business Operations portfolio."""
from __future__ import annotations
import pandas as pd
DEFAULT_WEIGHTS={'impact':.35,'confidence':.25,'ease':.15,'time_to_impact':.15,'strategic_alignment':.10}

def score(df:pd.DataFrame,weights=None):
    weights=weights or DEFAULT_WEIGHTS;x=df.copy();x['priority_score']=0.0
    for c,w in weights.items():x['priority_score']+=x[c].astype(float)*w
    return x.sort_values('priority_score',ascending=False)

def portfolio(df:pd.DataFrame,capacity_points:float):
    x=score(df);selected=[];used=0.0
    for _,r in x.iterrows():
        if used+r['effort_points']<=capacity_points:selected.append(r.to_dict());used+=r['effort_points']
    return pd.DataFrame(selected),used
