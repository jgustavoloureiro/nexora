-- Measures handoff waiting, rework and SLA conformance across the revenue journey.
with ordered as (
 select case_id,activity,owner_team,event_ts,
        lag(activity) over(partition by case_id order by event_ts) prev_activity,
        lag(owner_team) over(partition by case_id order by event_ts) prev_team,
        lag(event_ts) over(partition by case_id order by event_ts) prev_ts
 from process_event_log
), handoffs as (
 select *, extract(epoch from (event_ts-prev_ts))/3600.0 wait_hours
 from ordered where prev_team is not null and prev_team<>owner_team
)
select prev_team||' → '||owner_team handoff, count(*) handoffs,
       percentile_cont(0.5) within group(order by wait_hours) p50_wait_hours,
       percentile_cont(0.9) within group(order by wait_hours) p90_wait_hours,
       avg(case when wait_hours>24 then 1.0 else 0.0 end) breach_rate
from handoffs group by 1 order by p90_wait_hours desc;
