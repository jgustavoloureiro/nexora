-- Nexora synthetic VoC: theme incidence and churn risk ratio
with tagged as (
    select distinct e.account_id, e.theme, a.churned
    from qualitative_evidence e
    join accounts a using(account_id)
), base as (
    select avg(cast(churned as double)) as base_churn from accounts
)
select theme,
       count(*) as tagged_accounts,
       avg(cast(churned as double)) as theme_churn,
       avg(cast(churned as double)) / nullif((select base_churn from base),0) as risk_ratio
from tagged
group by theme
order by risk_ratio desc;
