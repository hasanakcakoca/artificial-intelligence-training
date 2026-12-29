"""Geçmişe dönük test (backtest): yalnızca geçmişi görüp sonraki 28 günü tahmin et."""

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor

from sayisal_tahmin.data import load
from sayisal_tahmin.features import build
from sayisal_tahmin.predict import anomaly_mask
from sayisal_tahmin.train import fit

HORIZON = 28
FOLDS = 6


def main() -> None:
    frame = load()
    errors: dict[str, list] = {
        "temel (geçen haftayı tekrarla)": [],
        "gradient boosting": [],
        "doğrusal (Huber)": [],
    }
    for fold in range(FOLDS, 0, -1):
        cut = len(frame) - fold * HORIZON
        past, future = frame.iloc[:cut], frame.iloc[cut : cut + HORIZON]
        boosting = HistGradientBoostingRegressor(random_state=0).fit(build(past), past.sales)
        predictions = {
            "temel (geçen haftayı tekrarla)": np.resize(past.sales.to_numpy()[-7:], HORIZON),
            "gradient boosting": boosting.predict(build(future)),
            "doğrusal (Huber)": np.exp(fit(past).predict(build(future))),
        }
        for name, predicted in predictions.items():
            errors[name].extend(np.abs(future.sales - predicted) / future.sales)

    print(f"Ortalama yüzde hata (MAPE), {FOLDS} x {HORIZON} gün:")
    for name, values in errors.items():
        print(f"  {name:32} {np.mean(values):.1%}")

    if "anomaly" in frame:
        flagged = anomaly_mask(frame, fit(frame))
        hits = int((flagged & (frame.anomaly == 1)).sum())
        print(
            f"\nAnomali: {int(frame.anomaly.sum())} gerçek, {int(flagged.sum())} işaretli, "
            f"{hits} isabet (kesinlik={hits / max(flagged.sum(), 1):.0%}, "
            f"duyarlılık={hits / max(frame.anomaly.sum(), 1):.0%})"
        )


if __name__ == "__main__":
    main()
