"""Eğit, ölç, ONNX'e çevir, sözlüğü ve test örneklerini yaz."""

import json
from pathlib import Path

import torch
from data import PRODUCTS, generate
from tokenizer import MAX_LENGTH, encode, trigrams
from torch import nn

MODEL_DIR = Path(__file__).resolve().parents[1] / "model"
# Diller arası farkların en çok çıktığı zor girdiler
TRICKY = [
    "IŞIKLI İNCİ KÜPE",
    "ÇİZME — Kadın, 38 NUMARA!!!",
    "Volt kulaklık 🎧 (2'li)",
    "Nova  spor\tayakkabı",
    "§§§ ???",
    "",
]


class Classifier(nn.Module):
    """Parçaların vektörlerinin ortalaması -> kategori. Küçük ve hızlı."""

    def __init__(self, vocab_size: int, classes: int, dim: int = 32):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, dim, padding_idx=0)
        self.output = nn.Linear(dim, classes)

    def logits(self, ids):
        mask = (ids != 0).unsqueeze(-1)  # dolgu (0) ortalamaya katılmaz
        total = (self.embedding(ids) * mask).sum(1)
        return self.output(total / mask.sum(1).clamp(min=1))

    def forward(self, ids):
        return torch.softmax(self.logits(ids), dim=1)


def tensors(rows, vocab):
    ids = torch.tensor([encode(text, vocab) for text, _ in rows])
    return ids, torch.tensor([label for _, label in rows])


def main() -> None:
    torch.manual_seed(0)
    train, known, unseen = generate()
    # Sözlük YALNIZCA eğitim verisinden kurulur. 0 = dolgu.
    grams = sorted({g for text, _ in train for g in trigrams(text)})
    vocab = {g: i for i, g in enumerate(grams, start=1)}

    x, y = tensors(train, vocab)
    model = Classifier(len(vocab) + 1, len(PRODUCTS))
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    for epoch in range(1, 9):
        total = 0.0
        for index in torch.randperm(len(x)).split(64):
            loss = nn.functional.cross_entropy(model.logits(x[index]), y[index])
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total += loss.item() * len(index)
        print(f"tur {epoch}  kayıp={total / len(x):.4f}")

    model.eval()
    print(f"\nsözlük: {len(vocab)} parça")
    with torch.no_grad():
        for name, rows in (("tanıdık ürünler", known), ("görülmemiş ürünler", unseen)):
            ids, labels = tensors(rows, vocab)
            probability, predicted = model(ids).max(1)
            sure = probability >= 0.8
            print(
                f"{name:20} doğruluk={(predicted == labels).float().mean():.1%}  "
                f"emin olunan={sure.float().mean():.1%}  "
                f"emin olunanda doğruluk={(predicted == labels)[sure].float().mean():.1%}"
            )

    MODEL_DIR.mkdir(exist_ok=True)
    titles = TRICKY + [text for text, _ in known[::25]]
    ids = torch.tensor([encode(t, vocab) for t in titles])
    torch.onnx.export(
        model,
        (ids,),
        MODEL_DIR / "category.onnx",
        input_names=["ids"],
        output_names=["probabilities"],
        dynamic_axes={"ids": {0: "count"}, "probabilities": {0: "count"}},
        dynamo=False,
    )
    meta = {"labels": list(PRODUCTS), "max_length": MAX_LENGTH, "vocab": vocab}
    (MODEL_DIR / "vocab.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    with torch.no_grad():
        probabilities = model(ids).tolist()
    cases = [
        {"title": t, "ids": i, "probabilities": p}
        for t, i, p in zip(titles, ids.tolist(), probabilities, strict=True)
    ]
    (MODEL_DIR / "test_cases.json").write_text(
        json.dumps(cases, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"model, sözlük ve {len(cases)} test örneği yazıldı")


if __name__ == "__main__":
    main()
