-- One chronological evidence stream for every account.
SELECT account_id,event_time,event_type,event_name,event_value,source_system
FROM customer_event_spine
QUALIFY ROW_NUMBER() OVER(PARTITION BY account_id,event_time,event_name ORDER BY ingested_at DESC)=1
ORDER BY account_id,event_time;
