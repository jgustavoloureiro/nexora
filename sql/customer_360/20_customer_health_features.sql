-- Customer 360 feature mart used for churn diagnostics and CS prioritization.
with usage_30d as (
  select account_id, count(distinct event_date) active_days, sum(order_count) orders_30d,
         count(distinct user_id) active_users_30d
  from product_daily where event_date >= current_date - interval '30 day' group by 1
), usage_prev as (
  select account_id, sum(order_count) orders_prev_30d, count(distinct user_id) active_users_prev_30d
  from product_daily where event_date >= current_date - interval '60 day' and event_date < current_date - interval '30 day' group by 1
), support as (
  select account_id, count(*) tickets_30d, sum(case when category='Integration' then 1 else 0 end) integration_tickets_30d,
         avg(resolution_hours) avg_resolution_hours
  from support_tickets where created_at >= current_date - interval '30 day' group by 1
)
select a.account_id,a.segment,a.size,s.mrr,s.plan,coalesce(u.active_days,0) active_days_30d,
       coalesce(u.orders_30d,0) orders_30d, coalesce(p.orders_prev_30d,0) orders_prev_30d,
       (coalesce(u.orders_30d,0)-coalesce(p.orders_prev_30d,0))/nullif(p.orders_prev_30d,0) orders_growth_30d,
       coalesce(t.tickets_30d,0) tickets_30d,coalesce(t.integration_tickets_30d,0) integration_tickets_30d,
       o.completed_at is not null onboarding_complete, e.connected_at is not null erp_connected
from accounts a join subscriptions s using(account_id)
left join usage_30d u using(account_id) left join usage_prev p using(account_id)
left join support t using(account_id) left join onboarding o using(account_id) left join erp_integrations e using(account_id);
