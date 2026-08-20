"""Decision memo primitives: evidence, sizing and explicit confidence."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Iterable

@dataclass(frozen=True)
class Evidence:
    statement: str
    confidence: float
    source_type: str

@dataclass(frozen=True)
class DecisionOption:
    name: str
    annual_value: float
    implementation_cost: float
    probability_of_success: float
    time_to_value_months: float
    evidence: tuple[Evidence,...]=field(default_factory=tuple)

    @property
    def expected_value(self) -> float:
        return self.annual_value*self.probability_of_success-self.implementation_cost

    @property
    def evidence_confidence(self) -> float:
        if not self.evidence:
            return 0.0
        weights={'experiment':1.0,'causal':0.95,'model':0.75,'observational':0.60,'qualitative':0.45}
        num=sum(e.confidence*weights.get(e.source_type,0.5) for e in self.evidence)
        den=sum(weights.get(e.source_type,0.5) for e in self.evidence)
        return num/den if den else 0.0


def prioritize(options: Iterable[DecisionOption]) -> list[DecisionOption]:
    def score(o:DecisionOption):
        speed=1/(1+max(0.0,o.time_to_value_months))
        return o.expected_value*(0.7+0.3*o.evidence_confidence)*(0.8+0.2*speed)
    return sorted(options,key=score,reverse=True)
