-- Example metric spine for funnel leakage by cohort/channel.
WITH funnel AS (
 SELECT source,
        COUNT(*) AS opportunities,
        SUM(CASE WHEN status='Closed Won' THEN 1 ELSE 0 END) AS won,
        SUM(CASE WHEN status='Closed Won' THEN amount_mrr ELSE 0 END) AS won_mrr,
        AVG(days_in_stage) AS avg_aging
 FROM opportunities
 GROUP BY 1
)
SELECT *, won * 1.0 / NULLIF(opportunities,0) AS win_rate
FROM funnel
ORDER BY win_rate DESC;
