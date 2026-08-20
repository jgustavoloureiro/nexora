WITH milestones AS (
 SELECT account_id, trial_started_at,
        MIN(CASE WHEN event_name='first_order' THEN event_time END) AS first_order_at,
        MIN(CASE WHEN event_name='erp_connected' THEN event_time END) AS erp_at,
        MIN(CASE WHEN event_name='second_active_user' THEN event_time END) AS multi_user_at
 FROM product_events
 GROUP BY 1,2
)
SELECT account_id,
       DATE_DIFF('hour',trial_started_at,COALESCE(first_order_at,erp_at,multi_user_at))/24.0 AS ttfv_days,
       CASE WHEN first_order_at <= trial_started_at + INTERVAL 7 DAY THEN 1 ELSE 0 END AS activated_d7
FROM milestones;
