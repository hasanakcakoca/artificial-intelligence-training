"""Tarihten, gelecekte de bilinebilecek özellikler üretir."""

import numpy as np
import pandas as pd

ORIGIN = pd.Timestamp("2024-01-01")


def build(frame: pd.DataFrame) -> pd.DataFrame:
    day = frame.date.dt.day_of_year.to_numpy()
    features = {
        "trend": (frame.date - ORIGIN).dt.days / 365,
        "campaign": frame.campaign,
    }
    for weekday in range(7):
        features[f"weekday_{weekday}"] = (frame.date.dt.day_of_week == weekday).astype(int)
    for k in (1, 2):  # yıllık döngü: sinüs ve kosinüs
        features[f"sin_{k}"] = np.sin(2 * np.pi * k * day / 365)
        features[f"cos_{k}"] = np.cos(2 * np.pi * k * day / 365)
    return pd.DataFrame(features, index=frame.index)
