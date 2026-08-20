"""Opportunity sizing with explicit assumptions and confidence haircut."""
from __future__ import annotations
from dataclasses import dataclass, asdict

@dataclass
class Opportunity:
    name:str
    eligible_accounts:int
    expected_uplift:float
    monthly_arpa:float
    months:int=12
    gross_margin:float=.82
    confidence:float=.75
    implementation_cost:float=0.0
    def gross_arr(self):return self.eligible_accounts*self.expected_uplift*self.monthly_arpa*self.months
    def contribution_value(self):return self.gross_arr()*self.gross_margin
    def risk_adjusted_value(self):return self.contribution_value()*self.confidence-self.implementation_cost
    def audit(self):
        d=asdict(self);d.update({'gross_arr':self.gross_arr(),'contribution_value':self.contribution_value(),'risk_adjusted_value':self.risk_adjusted_value()});return d

def rank(opportunities):return sorted([o.audit() for o in opportunities],key=lambda x:x['risk_adjusted_value'],reverse=True)
