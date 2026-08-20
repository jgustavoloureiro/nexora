-- Customer health operational view
select
    a.account_id,
    a.segment,
    a.company_size,
    a.plan,
    a.channel,
    a.erp_connected,
    a.ecommerce_active,
    u.month,
    u.mrr,
    u.orders_count,
    u.support_tickets,
    u.product_adoption_score,
    case
        when u.product_adoption_score >= 72 then 'Green'
        when u.product_adoption_score >= 55 then 'Yellow'
        when u.product_adoption_score >= 38 then 'Orange'
        else 'Red'
    end as health_status
from accounts a
join usage_monthly u using(account_id);
