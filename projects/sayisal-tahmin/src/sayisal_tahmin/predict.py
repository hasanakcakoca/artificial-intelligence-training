"""İleriye dönük tahmin ve geçmişteki anormal günler."""

import joblib
import numpy as np
import pandas as pd

from sayisal_tahmin.data import load
from sayisal_tahmin.features import build
from sayisal_tahmin.train import MODEL_FILE


def _model():
    if not MODEL_FILE.exists():
        raise FileNotFoundError("Model yok. Önce: python -m sayisal_tahmin.train")
    return joblib.load(MODEL_FILE)


def forecast(days: int = 14, campaign_days: list[int] | None = None) -> list[dict]:
    """`campaign_days`: kampanya planlanan günler (1 = yarın)."""
    last = load().date.max()
    future = pd.DataFrame({"date": pd.date_range(last + pd.Timedelta(days=1), periods=days)})
    future["campaign"] = [int(i in set(campaign_days or [])) for i in range(1, days + 1)]
    predicted = np.exp(_model().predict(build(future)))
    return [
        {"date": str(d.date()), "sales": round(float(s)), "campaign": int(c)}
        for d, s, c in zip(future.date, predicted, future.campaign, strict=True)
    ]


def anomaly_mask(frame: pd.DataFrame, model, threshold: float = 4.0):
    """Modelin beklentisinden aşırı sapan günler (medyana dayalı z skoru)."""
    residual = np.log(frame.sales.clip(lower=1)) - model.predict(build(frame))
    mad = np.median(np.abs(residual - np.median(residual)))
    return (np.abs(residual - np.median(residual)) / (1.4826 * mad)) > threshold


def anomalies(limit: int = 20) -> list[dict]:
    frame, model = load(), _model()
    expected = np.exp(model.predict(build(frame)))
    flagged = frame.assign(expected=expected)[anomaly_mask(frame, model)].tail(limit)
    return [
        {"date": str(r.date.date()), "sales": int(r.sales), "expected": round(float(r.expected))}
        for r in flagged.itertuples()
    ]


if __name__ == "__main__":
    for row in forecast(7):
        print(row["date"], row["sales"])
    print("\nSon anormal günler:")
    for row in anomalies(5):
        print(f"{row['date']}  satış={row['sales']}  beklenen={row['expected']}")
