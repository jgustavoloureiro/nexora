-- MRR Waterfall by month
with movements as (
    select
        month,
        movement_type,
        sum(mrr_delta) as mrr_delta
    from mrr_movements
    group by 1,2
), pivoted as (
    select
        month,
        sum(case when movement_type = 'retained' then ending_mrr else 0 end) as retained_mrr,
        sum(case when movement_type = 'expansion' then mrr_delta else 0 end) as expansion_mrr,
        -sum(case when movement_type = 'contraction' then mrr_delta else 0 end) as contraction_mrr,
        -sum(case when movement_type = 'churn' then mrr_delta else 0 end) as churn_mrr
    from mrr_movements
    group by 1
)
select * from pivoted order by month;
