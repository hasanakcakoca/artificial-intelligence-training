"""Eğitimde görülmeyen cümle kalıplarında modelleri karşılaştırır."""

from sklearn.metrics import accuracy_score, classification_report, f1_score

from metin_siniflandirma.data import load
from metin_siniflandirma.predict import _load
from ortak.ollama import OllamaError, embed


def main() -> None:
    train, test = load()
    majority = [train.label.mode()[0]] * len(test)
    results = {"temel (hep aynı sınıf)": majority}
    results["TF-IDF"] = _load("tfidf").predict(test.text)
    try:
        results["embedding"] = _load("embedding").predict(embed(list(test.text)))
    except (OllamaError, FileNotFoundError) as error:
        print(f"Embedding atlandı: {error}")

    for name, predicted in results.items():
        acc = accuracy_score(test.label, predicted)
        f1 = f1_score(test.label, predicted, average="macro", zero_division=0)
        print(f"{name:24} doğruluk={acc:.1%}  macro-F1={f1:.3f}")

    best = list(results)[-1]
    print(f"\n{best} ayrıntısı:\n{classification_report(test.label, results[best])}")


if __name__ == "__main__":
    main()
