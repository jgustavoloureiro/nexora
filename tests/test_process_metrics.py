import pandas as pd
from src.process_intelligence.process_metrics import case_cycle_time, rework_rate

def test_cycle_time_non_negative():
    e=pd.DataFrame({'process_id':['P1','P1'],'case_id':['C1','C1'],'activity':['A','B'],'event_time':['2026-01-01 10:00','2026-01-01 12:00'],'rework':[0,0]})
    out=case_cycle_time(e)
    assert out.loc[0,'cycle_hours']==2

def test_rework_rate():
    e=pd.DataFrame({'process_id':['P1','P1'],'activity':['A','A'],'case_id':['C1','C2'],'rework':[1,0]})
    out=rework_rate(e)
    assert out.loc[0,'rework_rate']==0.5
