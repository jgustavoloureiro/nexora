def nrr(starting_mrr, expansion_mrr, contraction_mrr, churn_mrr):
    return (starting_mrr + expansion_mrr - contraction_mrr - churn_mrr) / starting_mrr if starting_mrr else None

def grr(starting_mrr, contraction_mrr, churn_mrr):
    return (starting_mrr - contraction_mrr - churn_mrr) / starting_mrr if starting_mrr else None

def ltv(arpa, gross_margin, monthly_revenue_churn):
    return (arpa * gross_margin) / max(monthly_revenue_churn, 0.005)

def cac_payback(cac, arpa, gross_margin):
    return cac / (arpa * gross_margin) if arpa and gross_margin else None
