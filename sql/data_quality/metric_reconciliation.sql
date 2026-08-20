-- Reconciliation gate: a decision layer should never show a bridge that does not close.
SELECT month,
       prior_mrr + new_mrr + expansion_mrr + reactivation_mrr - contraction_mrr - churn_mrr AS calculated_ending_mrr,
       ending_mrr,
       ABS(calculated_ending_mrr-ending_mrr) AS difference,
       CASE WHEN difference <= 1 THEN 'OK' ELSE 'FAIL' END AS dq_status
FROM monthly_revenue_bridge;
