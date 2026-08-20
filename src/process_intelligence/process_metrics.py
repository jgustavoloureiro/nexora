"""Process Intelligence metrics for the Nexora Business Operations case.

All data is synthetic. Functions are intentionally small/auditable so the analytical
logic can be reviewed by a hiring manager instead of hidden in a dashboard.
"""
from __future__ import annotations
import pandas as pd


def case_cycle_time(events: pd.DataFrame) -> pd.DataFrame:
    e=events.copy(); e['event_time']=pd.to_datetime(e['event_time'])
    out=(e.groupby(['process_id','case_id'],as_index=False)
          .agg(start_at=('event_time','min'),end_at=('event_time','max'),events=('activity','size'),rework=('rework','sum')))
    out['cycle_hours']=(out['end_at']-out['start_at']).dt.total_seconds()/3600
    return out


def process_summary(events: pd.DataFrame) -> pd.DataFrame:
    cases=case_cycle_time(events)
    return (cases.groupby('process_id',as_index=False)
            .agg(cases=('case_id','nunique'),p50_cycle_hours=('cycle_hours','median'),p90_cycle_hours=('cycle_hours',lambda s:s.quantile(.9)),avg_rework=('rework','mean')))


def handoff_wait(events: pd.DataFrame) -> pd.DataFrame:
    e=events.copy();e['event_time']=pd.to_datetime(e['event_time']);e=e.sort_values(['case_id','event_time'])
    e['prev_lane']=e.groupby('case_id')['lane'].shift();e['prev_time']=e.groupby('case_id')['event_time'].shift()
    x=e[(e['prev_lane'].notna())&(e['lane']!=e['prev_lane'])].copy();x['wait_hours']=(x['event_time']-x['prev_time']).dt.total_seconds()/3600
    return x[['process_id','case_id','prev_lane','lane','activity','wait_hours']]


def rework_rate(events: pd.DataFrame) -> pd.DataFrame:
    return (events.groupby(['process_id','activity'],as_index=False)
            .agg(events=('case_id','size'),rework=('rework','sum'))
            .assign(rework_rate=lambda x:x.rework/x.events))
