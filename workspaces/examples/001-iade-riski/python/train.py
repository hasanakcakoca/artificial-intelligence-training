"""1. adım: veriyle modeli eğit, ölç, ONNX'e çevir."""

import json
from pathlib import Path

import numpy as np
import torch
from data import FEATURES, generate
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from torch import nn

MODEL_DIR = Path(__file__).resolve().parents[1] / "model"


class ReturnRisk(nn.Module):
    """Ölçekleme modelin İÇİNDE: C# ve Rust ham değerleri verir, hata yapamaz."""

    def __init__(self, mean: torch.Tensor, std: torch.Tensor):
        super().__init__()
        self.register_buffer("mean", mean)
        self.register_buffer("std", std)
        self.net = nn.Sequential(nn.Linear(len(FEATURES), 16), nn.ReLU(), nn.Linear(16, 1))

    def logits(self, x):
        return self.net((x - self.mean) / self.std)

    def forward(self, x):
        return torch.sigmoid(self.logits(x))  # 0-1 arası iade olasılığı


def report(name: str, y: np.ndarray, probability: np.ndarray) -> None:
    accuracy = accuracy_score(y, probability > 0.5)
    print(f"{name:28} doğruluk={accuracy:.1%}  AUC={roc_auc_score(y, probability):.3f}")


def export(model: ReturnRisk, samples: torch.Tensor) -> None:
    """2. adım: ONNX dosyası + diğer dillerin kendini sınayacağı örnekler."""
    MODEL_DIR.mkdir(exist_ok=True)
    torch.onnx.export(
        model,
        (samples,),
        MODEL_DIR / "return_risk.onnx",
        input_names=["features"],
        output_names=["risk"],
        dynamic_axes={"features": {0: "count"}, "risk": {0: "count"}},
        dynamo=False,
    )
    with torch.no_grad():
        risks = model(samples).squeeze(1).tolist()
    cases = [{"features": f, "risk": r} for f, r in zip(samples.tolist(), risks, strict=True)]
    (MODEL_DIR / "test_cases.json").write_text(json.dumps(cases, indent=2), encoding="utf-8")


def main() -> None:
    torch.manual_seed(0)
    x, y = generate()
    split = int(0.8 * len(x))  # %80 öğren, %20 sına
    x_train, y_train = torch.from_numpy(x[:split]), torch.from_numpy(y[:split])
    x_test, y_test = torch.from_numpy(x[split:]), y[split:]

    model = ReturnRisk(x_train.mean(0), x_train.std(0))
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    loss_fn = nn.BCEWithLogitsLoss()

    for epoch in range(1, 11):
        total = 0.0
        for index in torch.randperm(split).split(256):
            loss = loss_fn(model.logits(x_train[index]).squeeze(1), y_train[index])
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total += loss.item() * len(index)
        print(f"tur {epoch:2}  kayıp={total / split:.4f}")

    model.eval()
    with torch.no_grad():
        neural = model(x_test).squeeze(1).numpy()
    simple = make_pipeline(StandardScaler(), LogisticRegression()).fit(x[:split], y[:split])

    print()
    report("temel (hiç iade olmaz de)", y_test, np.zeros_like(y_test))
    report("lojistik regresyon", y_test, simple.predict_proba(x[split:])[:, 1])
    report("sinir ağı", y_test, neural)

    export(model, x_test[:20])
    print(f"\nmodel yazıldı: {MODEL_DIR / 'return_risk.onnx'}")


if __name__ == "__main__":
    main()
