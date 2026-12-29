import numpy as np

from sayisal_tahmin.data import generate
from sayisal_tahmin.features import build
from sayisal_tahmin.predict import anomaly_mask
from sayisal_tahmin.train import fit


def test_forecast_error_is_small_on_future_days():
    frame = generate()
    past, future = frame.iloc[:-28], frame.iloc[-28:]
    predicted = np.exp(fit(past).predict(build(future)))
    assert np.mean(np.abs(future.sales - predicted) / future.sales) < 0.15


def test_most_injected_anomalies_are_found():
    frame = generate()
    flagged = anomaly_mask(frame, fit(frame))
    assert (flagged & (frame.anomaly == 1)).sum() >= 0.8 * frame.anomaly.sum()
