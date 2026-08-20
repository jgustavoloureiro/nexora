SELECT process_id,activity,
       COUNT(*) AS events,
       SUM(rework) AS rework_events,
       SUM(duration_hours*rework) AS rework_hours,
       SUM(duration_hours*rework)/SUM(SUM(duration_hours*rework)) OVER() AS share_of_rework
FROM process_events
GROUP BY 1,2
ORDER BY rework_hours DESC;
