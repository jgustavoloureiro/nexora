-- Nexora synthetic revenue assurance: billing vs MRR movements
with billing as (
  select account_id, month, sum(net_amount) as billed_amount
  from invoices
  where status = 'paid'
  group by 1,2
), mrr as (
  select account_id, month, sum(mrr_delta) as mrr_delta
  from mrr_movements
  group by 1,2
)
select coalesce(b.account_id,m.account_id) account_id,
       coalesce(b.month,m.month) month,
       b.billed_amount, m.mrr_delta,
       coalesce(b.billed_amount,0)-coalesce(m.mrr_delta,0) as reconciliation_gap
from billing b full join mrr m using(account_id,month)
where abs(coalesce(b.billed_amount,0)-coalesce(m.mrr_delta,0)) > 1;
