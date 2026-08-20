import pandas as pd
from src.process_intelligence.process_mining import variants, touchless_rate

def test_variants_and_share_sum():
    df=pd.DataFrame({
        'case_id':['A','A','B','B','C','C'],
        'activity':['start','end','start','end','start','rework'],
        'timestamp':pd.to_datetime(['2026-01-01','2026-01-02','2026-01-01','2026-01-03','2026-01-01','2026-01-02']),
        'is_manual':[0,0,0,0,0,1]})
    out=variants(df)
    assert round(out['share'].sum(),8)==1
    assert len(out)==2
    assert touchless_rate(df)==2/3
