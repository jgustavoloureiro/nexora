-- Process cycle time and p90. DuckDB/Postgres-style analytical SQL.
WITH cases AS (
  SELECT process_id, case_id,
         MIN(event_time) AS start_at,
         MAX(event_time) AS end_at,
         SUM(rework) AS rework_events
  FROM process_events
  GROUP BY 1,2
)
SELECT process_id,
       COUNT(*) AS cases,
       MEDIAN(DATE_DIFF('hour', start_at, end_at)) AS p50_cycle_h,
       QUANTILE_CONT(DATE_DIFF('hour', start_at, end_at), 0.90) AS p90_cycle_h,
       AVG(rework_events) AS avg_rework
FROM cases
GROUP BY 1
ORDER BY p90_cycle_h DESC;
