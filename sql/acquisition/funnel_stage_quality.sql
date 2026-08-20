-- Cohort-quality view: acquisition is only "good" if downstream outcomes hold.
SELECT source, segment,
       COUNT(DISTINCT lead_id) AS leads,
       COUNT(DISTINCT CASE WHEN trial_started=1 THEN lead_id END) AS trials,
       COUNT(DISTINCT CASE WHEN activated_d7=1 THEN lead_id END) AS activated,
       COUNT(DISTINCT CASE WHEN paid=1 THEN lead_id END) AS paid,
       AVG(cac_allocated) AS cac,
       AVG(ttfv_days) AS avg_ttfv,
       AVG(churn_d90) AS churn_d90
FROM acquisition_customer_spine
GROUP BY 1,2;
