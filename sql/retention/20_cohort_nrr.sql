-- Revenue retention by acquisition cohort, preserving expansion/contraction.
with base as (
 select account_id,date_trunc('month',start_date)::date cohort_month,start_mrr from subscriptions
), snap as (
 select s.account_id,date_trunc('month',s.snapshot_date)::date snapshot_month,s.mrr,b.cohort_month,b.start_mrr,
        ((extract(year from age(date_trunc('month',s.snapshot_date),b.cohort_month))*12)+extract(month from age(date_trunc('month',s.snapshot_date),b.cohort_month)))::int age_month
 from subscription_snapshots s join base b using(account_id)
)
select cohort_month,age_month,sum(mrr)/nullif(sum(start_mrr),0) nrr,count(distinct account_id) accounts
from snap group by 1,2 order by 1,2;
