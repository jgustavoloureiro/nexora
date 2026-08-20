"""Retention and survival helpers used by the analytical notebooks."""
from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from typing import Iterable

@dataclass(frozen=True)
class AccountEvent:
    account_id: str
    cohort: str
    age_month: int
    active: bool
    mrr: float


def logo_retention(events: Iterable[AccountEvent]) -> dict[tuple[str,int],float]:
    grouped: dict[tuple[str,int], list[AccountEvent]] = defaultdict(list)
    for e in events:
        grouped[(e.cohort,e.age_month)].append(e)
    base={cohort:len(rows) for (cohort,age),rows in grouped.items() if age==0}
    out={}
    for (cohort,age),rows in grouped.items():
        denom=base.get(cohort,0)
        out[(cohort,age)]=sum(r.active for r in rows)/denom if denom else 0.0
    return out


def revenue_retention(events: Iterable[AccountEvent]) -> dict[tuple[str,int],float]:
    grouped: dict[tuple[str,int], list[AccountEvent]] = defaultdict(list)
    for e in events:
        grouped[(e.cohort,e.age_month)].append(e)
    base={cohort:sum(r.mrr for r in rows) for (cohort,age),rows in grouped.items() if age==0}
    out={}
    for (cohort,age),rows in grouped.items():
        denom=base.get(cohort,0.0)
        out[(cohort,age)]=sum(r.mrr for r in rows)/denom if denom else 0.0
    return out


def kaplan_meier(durations: Iterable[int], observed: Iterable[bool]) -> list[tuple[int,float]]:
    """Small dependency-free Kaplan–Meier estimator for educational use."""
    pairs=sorted(zip(durations,observed), key=lambda x:x[0])
    if not pairs:
        return []
    at_risk=len(pairs); survival=1.0; curve=[(0,1.0)]
    times=sorted({d for d,_ in pairs})
    for t in times:
        at_t=[o for d,o in pairs if d==t]
        events=sum(bool(o) for o in at_t)
        censored=len(at_t)-events
        if at_risk and events:
            survival*=1-events/at_risk
            curve.append((t,survival))
        at_risk-=events+censored
    return curve
