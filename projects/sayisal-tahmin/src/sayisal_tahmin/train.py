"""Satış tahmin modeli. Logaritma sayesinde çarpımsal etkiler toplamsal hale gelir."""

import joblib
import numpy as np
from sklearn.linear_model import HuberRegressor

from sayisal_tahmin.data import PROJECT, load
from sayisal_tahmin.features import build

MODEL_FILE = PROJECT / "artifacts" / "model.joblib"


def fit(frame):
    # Huber: anormal günlerin modeli kendine çekmesini sınırlar.
    model = HuberRegressor(alpha=1e-4, max_iter=2000)
    return model.fit(build(frame), np.log(frame.sales.clip(lower=1)))


def main() -> None:
    frame = load()
    MODEL_FILE.parent.mkdir(exist_ok=True)
    joblib.dump(fit(frame), MODEL_FILE)
    print(f"model eğitildi: {len(frame)} gün, son tarih {frame.date.max().date()}")


if __name__ == "__main__":
    main()
