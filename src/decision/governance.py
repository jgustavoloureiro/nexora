"""Decision-governance primitives for the synthetic Nexora operating system."""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Decision:
    decision_id: str
    hypothesis: str
    owner: str
    due_date: date
    expected_impact: float
    confidence: float
    status: str = "proposed"

    @property
    def risk_adjusted_impact(self) -> float:
        return self.expected_impact * self.confidence


def prioritize(decisions: list[Decision]) -> list[Decision]:
    return sorted(decisions, key=lambda d: d.risk_adjusted_impact, reverse=True)
