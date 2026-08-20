# Data dictionary

## leads.csv
- lead_id: identificador do lead.
- lead_month: mês de entrada.
- channel: origem de aquisição.
- segment: tipo de operação B2B.
- company_size: porte.
- region: região.
- started_trial: se iniciou teste.
- trial_start_date: data do trial.

## accounts.csv
- account_id: identificador da conta.
- start_date: data de conversão para cliente.
- plan: plano contratado.
- initial_mrr: MRR inicial.
- discount: desconto comercial.
- time_to_first_value_days: dias até primeiro valor.
- activated_in_trial: ativação durante trial.
- erp_connected: integração ERP concluída.
- ecommerce_active, pay_active, crm_active: adoção de módulos.
- status, churn_date, churn_reason: status da conta.

## usage_monthly.csv
- orders_count: pedidos emitidos.
- logins: logins mensais.
- crm_tasks: tarefas CRM.
- ecommerce_sessions: sessões no e-commerce B2B.
- erp_success_rate: sucesso da integração ERP.
- support_tickets: chamados de suporte.
- product_adoption_score: escore comportamental de adoção.
- health_status: faixa de saúde.

## mrr_movements.csv
- movement_type: retained, expansion, contraction, churn.
- mrr_delta: variação de MRR.
- ending_mrr: MRR final da conta no mês.
