-- Nexora synthetic process event log: variant frequency and cycle time
with ordered as (
    select case_id, process_id, activity, event_ts,
           row_number() over(partition by case_id order by event_ts) as seq
    from process_events
), paths as (
    select process_id, case_id,
           string_agg(activity, ' -> ' order by seq) as process_variant,
           datediff('hour', min(event_ts), max(event_ts)) as cycle_hours
    from ordered
    group by process_id, case_id
)
select process_id, process_variant,
       count(*) as cases,
       avg(cycle_hours) as avg_cycle_hours,
       percentile_cont(0.9) within group(order by cycle_hours) as p90_cycle_hours
from paths
group by process_id, process_variant
order by cases desc;
