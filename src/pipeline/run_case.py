"""Minimal orchestrator showing how the case can be reproduced outside the HTML."""
from __future__ import annotations
from pathlib import Path
import pandas as pd
from src.crm.crm_ops import pipeline_health, channel_win_rate
from src.process_intelligence.process_metrics import process_summary, handoff_wait

ROOT=Path(__file__).resolve().parents[2]

def run():
    raw=ROOT/'data'/'raw';processed=ROOT/'data'/'processed';processed.mkdir(exist_ok=True)
    events=pd.read_csv(raw/'process_events.csv');opps=pd.read_csv(raw/'opportunities.csv')
    process_summary(events).to_csv(processed/'process_summary_v4.csv',index=False)
    handoff_wait(events).to_csv(processed/'handoff_wait_v4.csv',index=False)
    pipeline_health(opps).to_csv(processed/'pipeline_health_v4.csv',index=False)
    channel_win_rate(opps).to_csv(processed/'channel_win_rate_v4.csv',index=False)
    print('V4 marts generated in',processed)

if __name__=='__main__':run()
