from src.analytics.pipeline_forecast import forecast_accuracy

def test_forecast_accuracy():
    assert round(forecast_accuracy(100,90),2)==0.90
    assert forecast_accuracy(0,90)==0.0
