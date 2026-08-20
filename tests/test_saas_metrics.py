from src.metrics.saas_metrics import nrr, grr

def test_nrr():
    assert round(nrr(100, 20, 5, 10), 2) == 1.05

def test_grr():
    assert round(grr(100, 5, 10), 2) == 0.85
