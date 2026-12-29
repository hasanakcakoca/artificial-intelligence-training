"""İki yaklaşımı eğitir: TF-IDF (kelime parçaları) ve embedding (anlam)."""

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from metin_siniflandirma.data import PROJECT, load
from ortak.ollama import OllamaError, embed

ARTIFACTS = PROJECT / "artifacts"


def train_tfidf(texts, labels):
    model = make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5)),
        LogisticRegression(max_iter=1000, alpha=0.2),
    )
    return model.fit(texts, labels)


def train_embedding(texts, labels):
    return LogisticRegression(max_iter=1000, alpha=0.2).fit(embed(list(texts)), labels)


def main() -> None:
    train, _ = load()
    ARTIFACTS.mkdir(exist_ok=True)
    joblib.dump(train_tfidf(train.text, train.label), ARTIFACTS / "tfidf.joblib")
    print(f"TF-IDF modeli eğitildi ({len(train)} örnek)")
    try:
        joblib.dump(train_embedding(train.text, train.label), ARTIFACTS / "embedding.joblib")
        print("Embedding modeli eğitildi")
    except OllamaError as error:
        print(f"Embedding modeli atlandı: {error}")


if __name__ == "__main__":
    main()
