"""Sepetlerden ürün vektörleri öğren, basit yöntemlerle karşılaştır, ONNX'e çevir."""

import json
from pathlib import Path

import numpy as np
import torch
from data import MAX_BASKET, PRODUCTS, generate
from torch import nn

MODEL_DIR = Path(__file__).resolve().parents[1] / "model"
TOP_K = 3


def pad(basket: list[int]) -> list[int]:
    return basket[:MAX_BASKET] + [0] * (MAX_BASKET - len(basket[:MAX_BASKET]))


class Recommender(nn.Module):
    """Sepetteki ürün vektörlerinin ortalaması -> her ürün için puan."""

    def __init__(self, products: int, dim: int = 16):
        super().__init__()
        self.embedding = nn.Embedding(products, dim, padding_idx=0)
        nn.init.normal_(self.embedding.weight, std=0.1)
        with torch.no_grad():
            self.embedding.weight[0] = 0
        self.bias = nn.Parameter(torch.zeros(products))  # popülerlik payı

    def logits(self, basket):
        mask = (basket != 0).unsqueeze(-1)
        total = (self.embedding(basket) * mask).sum(1)
        context = total / mask.sum(1).clamp(min=1)
        # Puan = sepet vektörü · ürün vektörü. Aynı tablo iki yerde kullanılır,
        # böylece birlikte alınan ürünlerin vektörleri birbirine yaklaşır.
        return context @ self.embedding.weight.T + self.bias

    def forward(self, basket):
        # Sepettekiler ve "boş yer" önerilmez. Kural modelin içinde: her dilde aynı.
        in_basket = torch.zeros(basket.shape[0], self.bias.shape[0])
        in_basket = in_basket.scatter(1, basket, 1.0)
        in_basket[:, 0] = 1.0
        probability = torch.softmax(self.logits(basket).masked_fill(in_basket > 0, -1e9), dim=1)
        scores, items = probability.topk(TOP_K, dim=1)
        return items, scores


def hit_rate(score_rows: np.ndarray, contexts, targets) -> float:
    """Sepetten gizlenen ürün ilk TOP_K öneride mi?"""
    hits = 0
    for scores, context, target in zip(score_rows, contexts, targets, strict=True):
        scores = scores.astype(float)
        scores[[0, *context]] = -np.inf
        hits += target in np.argsort(-scores)[:TOP_K]
    return hits / len(targets)


def main() -> None:
    torch.manual_seed(0)
    baskets = generate()
    split = int(0.8 * len(baskets))
    size = len(PRODUCTS)

    # Eğitim örneği: sepetten bir ürünü gizle, kalanlardan onu tahmin et.
    contexts, targets = [], []
    for basket in baskets[:split]:
        for i, target in enumerate(basket):
            contexts.append(pad(basket[:i] + basket[i + 1 :]))
            targets.append(target)
    x, y = torch.tensor(contexts), torch.tensor(targets)

    model = Recommender(size)
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    for epoch in range(1, 9):
        total = 0.0
        for index in torch.randperm(len(x)).split(256):
            loss = nn.functional.cross_entropy(model.logits(x[index]), y[index])
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total += loss.item() * len(index)
        print(f"tur {epoch}  kayıp={total / len(x):.4f}")
    model.eval()

    test_contexts = [basket[1:] for basket in baskets[split:]]
    test_targets = [basket[0] for basket in baskets[split:]]
    popularity = np.zeros(size)
    together = np.zeros((size, size))
    for basket in baskets[:split]:
        popularity[basket] += 1
        for item in basket:
            together[item, basket] += 1
    with torch.no_grad():
        neural = model.logits(torch.tensor([pad(c) for c in test_contexts])).numpy()
    rows = {
        "temel: en çok satanlar": np.tile(popularity, (len(test_targets), 1)),
        "birlikte satın alma sayımı": np.array(
            [(together[c] / popularity[c, None]).sum(0) for c in test_contexts]
        ),
        "sinir ağı (embedding)": neural,
    }
    print()
    for name, scores in rows.items():
        print(f"{name:28} hit@{TOP_K}={hit_rate(scores, test_contexts, test_targets):.1%}")

    # Öğrenilen vektörler: birlikte alınan ürünler birbirine yaklaşır.
    vectors = nn.functional.normalize(model.embedding.weight.detach(), dim=1)
    print()
    for name in ("çadır", "biberon", "klavye"):
        similarity = vectors @ vectors[PRODUCTS.index(name)]
        nearest = [PRODUCTS[i] for i in similarity.topk(4).indices.tolist()[1:]]
        print(f"'{name}' vektörüne en yakınlar: {', '.join(nearest)}")

    export(model, [[], [1], [1, 2], [7, 8], [12], [18, 19, 20], [1, 12]])


def export(model: Recommender, samples: list[list[int]]) -> None:
    MODEL_DIR.mkdir(exist_ok=True)
    baskets = torch.tensor([pad(s) for s in samples])
    torch.onnx.export(
        model,
        (baskets,),
        MODEL_DIR / "recommender.onnx",
        input_names=["basket"],
        output_names=["items", "scores"],
        dynamic_axes={"basket": {0: "n"}, "items": {0: "n"}, "scores": {0: "n"}},
        dynamo=False,
    )
    with torch.no_grad():
        items, scores = model(baskets)
    cases = [
        {"basket": b, "items": i, "scores": s}
        for b, i, s in zip(samples, items.tolist(), scores.tolist(), strict=True)
    ]
    (MODEL_DIR / "test_cases.json").write_text(json.dumps(cases), encoding="utf-8")
    meta = {"products": PRODUCTS, "max_basket": MAX_BASKET}
    (MODEL_DIR / "catalog.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    print(f"\nmodel, katalog ve {len(cases)} test örneği yazıldı")


if __name__ == "__main__":
    main()
