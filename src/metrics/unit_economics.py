"""Auditable SaaS unit economics helpers."""
def cac(sales_marketing_cost, new_customers):
    return sales_marketing_cost/new_customers if new_customers else None

def payback_months(cac_value, arpa, gross_margin):
    return cac_value/(arpa*gross_margin) if arpa and gross_margin else None

def ltv_simple(arpa, gross_margin, monthly_logo_churn):
    return (arpa*gross_margin)/monthly_logo_churn if monthly_logo_churn else None

def ltv_cac(ltv, cac_value):
    return ltv/cac_value if cac_value else None
