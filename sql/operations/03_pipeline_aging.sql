-- Opportunity aging: do not treat all open pipeline as equally healthy.
SELECT segment, source, stage,
       COUNT(*) AS opportunities,
       SUM(amount_mrr) AS pipeline_mrr,
       AVG(days_in_stage) AS avg_days_in_stage,
       SUM(CASE WHEN days_in_stage > 30 THEN amount_mrr ELSE 0 END) AS aged_pipeline_mrr
FROM opportunities
WHERE status NOT IN ('Closed Won','Closed Lost')
GROUP BY 1,2,3
ORDER BY aged_pipeline_mrr DESC;
