"""Simple, auditable A/B testing for proportions with confidence intervals and power."""
from __future__ import annotations
from math import sqrt
from scipy.stats import norm
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

def two_proportion_test(success_c,n_c,success_t,n_t,alpha=.05):
    p_c=success_c/n_c;p_t=success_t/n_t;pooled=(success_c+success_t)/(n_c+n_t)
    se=sqrt(pooled*(1-pooled)*(1/n_c+1/n_t));z=(p_t-p_c)/se if se else 0.0;p_value=2*(1-norm.cdf(abs(z)))
    se_diff=sqrt(p_c*(1-p_c)/n_c+p_t*(1-p_t)/n_t);crit=norm.ppf(1-alpha/2);diff=p_t-p_c
    return {'control_rate':p_c,'treatment_rate':p_t,'abs_uplift':diff,'rel_uplift':diff/p_c if p_c else None,'z':z,'p_value':p_value,'ci_low':diff-crit*se_diff,'ci_high':diff+crit*se_diff}

def required_sample_per_arm(baseline,mde,alpha=.05,power=.80):
    effect=abs(proportion_effectsize(baseline,baseline+mde));analysis=NormalIndPower();return int(analysis.solve_power(effect_size=effect,alpha=alpha,power=power,ratio=1)+.999)

def decision(result,guardrail_ok=True,alpha=.05):
    if result['p_value']<alpha and result['abs_uplift']>0 and guardrail_ok:return 'SCALE'
    if result['p_value']<alpha and result['abs_uplift']<0:return 'STOP'
    return 'LEARN_MORE'
