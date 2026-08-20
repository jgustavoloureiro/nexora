-- Pipeline velocity with stage aging and exit-quality controls.
with hist as (
 select opportunity_id,stage,changed_at,lead(changed_at) over(partition by opportunity_id order by changed_at) exited_at
 from opportunity_history
), duration as (
 select opportunity_id,stage,extract(epoch from (coalesce(exited_at,current_timestamp)-changed_at))/86400.0 days_in_stage
 from hist
)
select d.stage,count(distinct d.opportunity_id) opportunities,avg(d.days_in_stage) avg_days,
       percentile_cont(0.9) within group(order by d.days_in_stage) p90_days,
       avg(case when o.is_closed_won then 1.0 else 0.0 end) eventual_win_rate
from duration d join opportunities o using(opportunity_id) group by 1 order by avg_days desc;
