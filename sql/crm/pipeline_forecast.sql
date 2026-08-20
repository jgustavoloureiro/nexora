-- Nexora synthetic case: pipeline aging + calibrated forecast
with opp as (
    select
        opportunity_id,
        owner_id,
        segment,
        stage,
        amount,
        stage_entered_at,
        close_date,
        calibrated_probability,
        datediff('day', stage_entered_at, current_date) as stage_age_days
    from opportunities
    where is_closed = false
), scored as (
    select *,
        amount * calibrated_probability as expected_value,
        case
          when stage_age_days > 45 then 'critical'
          when stage_age_days > 30 then 'watch'
          else 'healthy'
        end as aging_status
    from opp
)
select * from scored order by expected_value desc;
