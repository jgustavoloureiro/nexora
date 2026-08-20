from src.decision.opportunity_sizing import Opportunity

def test_sizing_auditable():
    o=Opportunity('Activation',100,.04,1000,confidence=.75,implementation_cost=10000)
    assert o.gross_arr()==48000
    assert o.risk_adjusted_value()>0
