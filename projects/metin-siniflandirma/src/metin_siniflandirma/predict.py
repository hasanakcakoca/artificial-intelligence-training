"""Kullanım: uv run python -m metin_siniflandirma.predict "kargom nerede" """

import sys
from functools import lru_cache

import joblib

from metin_siniflandirma.data import PROJECT
from ortak.ollama import embed

ARTIFACTS = PROJECT / "artifacts"


@lru_cache
def _load(method: str):
    path = ARTIFACTS / f"{method}.joblib"
    if not path.exists():
        raise FileNotFoundError(f"{path.name} yok. Önce: python -m metin_siniflandirma.train")
    return joblib.load(path)


def predict(text: str, method: str = "embedding") -> dict:
    if method not in ("tfidf", "embedding"):
        raise ValueError("method 'tfidf' veya 'embedding' olmalı")
    model = _load(method)
    features = [text] if method == "tfidf" else embed([text])
    scores = dict(zip(model.classes_, map(float, model.predict_proba(features)[0]), strict=True))
    label = max(scores, key=scores.get)
    return {"label": label, "confidence": scores[label], "scores": scores, "method": method}


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "paketim nerede kaldı"
    for method in ("tfidf", "embedding"):
        try:
            result = predict(text, method)
            print(f"{method:10} -> {result['label']:8} güven={result['confidence']:.0%}")
        except Exception as error:  # komut satırında okunur hata yeterli
            print(f"{method:10} -> {error}")
