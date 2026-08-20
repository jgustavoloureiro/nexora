from src.experiments.ab_test import two_proportion_test,required_sample_per_arm

def test_positive_uplift():
    r=two_proportion_test(248,1000,287,1000);assert r['abs_uplift']>0

def test_sample_size_positive():
    assert required_sample_per_arm(.25,.03)>0
