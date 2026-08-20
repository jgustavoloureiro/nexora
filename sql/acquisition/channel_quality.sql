-- Acquisition quality by channel
select
    a.channel,
    count(distinct l.lead_id) as leads,
    count(distinct a.account_id) as customers,
    count(distinct a.account_id) * 1.0 / nullif(count(distinct l.lead_id), 0) as lead_to_customer_rate,
    avg(a.cac_estimate) as avg_cac,
    avg(a.initial_mrr) as avg_initial_mrr,
    avg(case when a.activated_in_trial then 1 else 0 end) as activation_rate,
    avg(case when a.erp_connected then 1 else 0 end) as erp_rate
from leads l
left join accounts a on a.lead_id = l.lead_id
group by 1
order by customers desc;
