"""Funnel diagnostic utilities for the Nexora Business Operations case.

The functions are intentionally framework-agnostic so the same business logic can be
used from notebooks, tests or a future API layer.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, Mapping

@dataclass(frozen=True)
class FunnelStage:
    name: str
    volume: float
    unit_value: float = 0.0

@dataclass(frozen=True)
class FunnelLeak:
    from_stage: str
    to_stage: str
    lost_volume: float
    conversion: float
    value_at_risk: float


def diagnose_funnel(stages: Iterable[FunnelStage]) -> list[FunnelLeak]:
    rows=list(stages)
    if len(rows)<2:
        return []
    out=[]
    for left,right in zip(rows,rows[1:]):
        if left.volume < 0 or right.volume < 0:
            raise ValueError('stage volumes must be non-negative')
        if right.volume > left.volume:
            raise ValueError(f'funnel is not monotonic: {right.name} > {left.name}')
        conversion=right.volume/left.volume if left.volume else 0.0
        lost=left.volume-right.volume
        out.append(FunnelLeak(left.name,right.name,lost,conversion,lost*left.unit_value))
    return out


def largest_leak(stages: Iterable[FunnelStage], by: str='value_at_risk') -> FunnelLeak | None:
    leaks=diagnose_funnel(stages)
    if not leaks:
        return None
    if by not in {'value_at_risk','lost_volume'}:
        raise ValueError('by must be value_at_risk or lost_volume')
    return max(leaks,key=lambda x:getattr(x,by))


def conversion_tree(metrics: Mapping[str,float]) -> dict[str,float]:
    """Return derived conversion rates from canonical funnel volumes."""
    required=('leads','qualified','trials','activated','paid')
    missing=[k for k in required if k not in metrics]
    if missing:
        raise KeyError(f'missing metrics: {missing}')
    def rate(a,b):
        return metrics[b]/metrics[a] if metrics[a] else 0.0
    return {
        'lead_to_qualified': rate('leads','qualified'),
        'qualified_to_trial': rate('qualified','trials'),
        'trial_to_activated': rate('trials','activated'),
        'activated_to_paid': rate('activated','paid'),
        'lead_to_paid': rate('leads','paid'),
    }
