"""Business data contracts for core revenue and CRM entities."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import Iterable, Any

@dataclass(frozen=True)
class ValidationIssue:
    entity: str
    key: str
    rule: str
    severity: str
    value: Any


def validate_subscription(row: dict) -> list[ValidationIssue]:
    issues=[]; key=str(row.get('account_id',''))
    if not key:
        issues.append(ValidationIssue('subscription',key,'account_id_required','error',None))
    mrr=row.get('mrr')
    if mrr is None or float(mrr)<0:
        issues.append(ValidationIssue('subscription',key,'mrr_non_negative','error',mrr))
    start=row.get('start_date'); churn=row.get('churn_date')
    if start and churn and churn<start:
        issues.append(ValidationIssue('subscription',key,'churn_after_start','error',(start,churn)))
    return issues


def validate_opportunity(row: dict) -> list[ValidationIssue]:
    issues=[]; key=str(row.get('opportunity_id',''))
    stages={'Discovery','Demo','Solution Fit','Proposal','Negotiation','Closed Won','Closed Lost'}
    if row.get('stage') not in stages:
        issues.append(ValidationIssue('opportunity',key,'valid_stage','error',row.get('stage')))
    amount=float(row.get('amount') or 0)
    if amount<0:
        issues.append(ValidationIssue('opportunity',key,'amount_non_negative','error',amount))
    if not row.get('owner_id'):
        issues.append(ValidationIssue('opportunity',key,'owner_required','warning',None))
    return issues


def reliability_score(issues: Iterable[ValidationIssue], records: int) -> float:
    if records<=0: return 0.0
    penalty={'error':1.0,'warning':0.35,'info':0.1}
    defects=sum(penalty.get(i.severity,0.5) for i in issues)
    return max(0.0,1-defects/records)
