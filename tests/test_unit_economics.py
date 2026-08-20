from src.metrics.unit_economics import cac,payback_months,ltv_simple,ltv_cac

def test_unit_economics_chain():
    c=cac(100000,20);assert c==5000
    p=payback_months(c,800,.8);assert round(p,3)==7.812
    l=ltv_simple(800,.8,.02);assert l==32000
    assert ltv_cac(l,c)==6.4
