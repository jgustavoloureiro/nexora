-- Monthly recurring revenue movement decomposition.
with monthly as (
 select account_id,date_trunc('month',snapshot_date)::date month,mrr,
        lag(mrr) over(partition by account_id order by snapshot_date) prior_mrr
 from subscription_snapshots
), movement as (
 select month,account_id,mrr,coalesce(prior_mrr,0) prior_mrr,
 case when prior_mrr is null or prior_mrr=0 and mrr>0 then 'new'
      when prior_mrr>0 and mrr=0 then 'churn'
      when mrr>prior_mrr then 'expansion'
      when mrr<prior_mrr then 'contraction' else 'retained' end movement_type,
 mrr-coalesce(prior_mrr,0) delta_mrr from monthly
)
select month, movement_type, count(*) accounts, sum(delta_mrr) delta_mrr
from movement group by 1,2 order by 1,2;
