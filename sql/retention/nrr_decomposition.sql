SELECT month,
       beginning_mrr,
       expansion_mrr,
       reactivation_mrr,
       contraction_mrr,
       churn_mrr,
       (beginning_mrr + expansion_mrr + reactivation_mrr - contraction_mrr - churn_mrr)/NULLIF(beginning_mrr,0) AS nrr,
       (beginning_mrr - contraction_mrr - churn_mrr)/NULLIF(beginning_mrr,0) AS grr
FROM monthly_revenue_bridge
ORDER BY month;
