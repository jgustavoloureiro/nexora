-- Cross-functional handoff waiting time.
WITH x AS (
 SELECT *,
        LAG(lane) OVER(PARTITION BY case_id ORDER BY event_time) AS prev_lane,
        LAG(event_time) OVER(PARTITION BY case_id ORDER BY event_time) AS prev_time
 FROM process_events
)
SELECT process_id, prev_lane, lane,
       COUNT(*) AS handoffs,
       AVG(DATE_DIFF('minute', prev_time, event_time))/60.0 AS avg_wait_h,
       QUANTILE_CONT(DATE_DIFF('minute', prev_time, event_time)/60.0, .90) AS p90_wait_h
FROM x
WHERE prev_lane IS NOT NULL AND prev_lane <> lane
GROUP BY 1,2,3
ORDER BY p90_wait_h DESC;
