"""Sentetik günlük satış verisi: trend + haftalık/yıllık döngü + kampanya + gürültü.

Birkaç güne bilerek anormallik eklenir; böylece anomali tespitini ölçebiliriz.
"""

from pathlib import Path

import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]
DATA_FILE = PROJECT / "data" / "sales.csv"


def generate(days: int = 1065, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", periods=days, freq="D")
    t = np.arange(days)
    weekly = np.array([0.9, 0.85, 0.9, 1.0, 1.15, 1.35, 1.1])[dates.day_of_week]
    yearly = 1 + 0.2 * np.sin(2 * np.pi * (dates.day_of_year.to_numpy() - 80) / 365)
    campaign = (rng.random(days) < 0.06).astype(int)
    sales = (200 + 0.15 * t) * weekly * yearly * (1 + 0.4 * campaign) + rng.normal(0, 12, days)

    anomaly = np.zeros(days, dtype=int)
    spikes = rng.choice(np.arange(30, days), 15, replace=False)
    sales[spikes] *= rng.choice([0.35, 1.9], len(spikes))
    anomaly[spikes] = 1
    return pd.DataFrame(
        {
            "date": dates,
            "sales": sales.round().astype(int),
            "campaign": campaign,
            "anomaly": anomaly,
        }
    )


def load() -> pd.DataFrame:
    """data/sales.csv (sütunlar: date,sales,campaign[,anomaly]). Yoksa üretilir."""
    if not DATA_FILE.exists():
        DATA_FILE.parent.mkdir(exist_ok=True)
        generate().to_csv(DATA_FILE, index=False)
    return pd.read_csv(DATA_FILE, parse_dates=["date"])
