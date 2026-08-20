-- Logo retention cohort
with cohort as (
    select account_id, date_trunc('month', start_date) as cohort_month
    from accounts
), monthly_active as (
    select account_id, date_trunc('month', month) as active_month
    from usage_monthly
), retention as (
    select
        c.cohort_month,
        date_diff('month', c.cohort_month, m.active_month) as age_month,
        count(distinct c.account_id) as active_customers
    from cohort c
    join monthly_active m on m.account_id = c.account_id
    group by 1,2
)
select * from retention order by cohort_month, age_month;
