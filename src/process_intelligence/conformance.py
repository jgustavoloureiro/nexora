"""Process conformance checks for synthetic BPMN/event-log scenarios."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, Sequence

@dataclass(frozen=True)
class TraceResult:
    case_id: str
    conformant: bool
    deviations: tuple[str,...]
    rework_count: int


def check_trace(case_id: str, activities: Sequence[str], allowed_edges: set[tuple[str,str]]) -> TraceResult:
    deviations=[]
    for a,b in zip(activities,activities[1:]):
        if (a,b) not in allowed_edges:
            deviations.append(f'{a} -> {b}')
    rework=max(0,len(activities)-len(set(activities)))
    return TraceResult(case_id,not deviations,tuple(deviations),rework)


def conformance_rate(results: Iterable[TraceResult]) -> float:
    rows=list(results)
    return sum(r.conformant for r in rows)/len(rows) if rows else 0.0


def variant_signature(activities: Sequence[str]) -> str:
    return ' > '.join(activities)


def handoff_count(owners: Sequence[str]) -> int:
    return sum(a!=b for a,b in zip(owners,owners[1:]))


def automation_readiness(manual_minutes: float, rule_based_minutes: float, exception_rate: float) -> float:
    total=max(0.0,manual_minutes)+max(0.0,rule_based_minutes)
    if not total:
        return 0.0
    repeatable=rule_based_minutes/total
    penalty=min(1.0,max(0.0,exception_rate))
    return max(0.0,min(1.0,repeatable*(1-0.55*penalty)))
