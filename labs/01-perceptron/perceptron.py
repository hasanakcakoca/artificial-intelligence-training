"""Tek nöronlu yapay zeka: perceptron (yalnızca NumPy)."""

import numpy as np

INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
GATES = {
    "AND (ikisi de 1)": np.array([0, 0, 0, 1]),
    "OR  (en az biri 1)": np.array([0, 1, 1, 1]),
    "XOR (yalnızca biri 1)": np.array([0, 1, 1, 0]),
}


def predict(x: np.ndarray, weights: np.ndarray, bias: float) -> int:
    """Ağırlıklı toplam eşiği geçerse 1, geçmezse 0."""
    return int(x @ weights + bias > 0)


def train(x: np.ndarray, y: np.ndarray, epochs: int = 20, lr: float = 0.1):
    weights, bias = np.zeros(x.shape[1]), 0.0
    for epoch in range(1, epochs + 1):
        mistakes = 0
        for row, target in zip(x, y, strict=True):
            error = target - predict(row, weights, bias)  # -1, 0 veya +1
            weights += lr * error * row
            bias += lr * error
            mistakes += int(error != 0)
        if mistakes == 0:
            return weights, bias, epoch
    return weights, bias, None


if __name__ == "__main__":
    for name, targets in GATES.items():
        w, b, epoch = train(INPUTS, targets)
        outputs = [predict(row, w, b) for row in INPUTS]
        status = f"{epoch}. turda öğrendi" if epoch else "ÖĞRENEMEDİ"
        print(f"{name:24} beklenen={targets.tolist()} tahmin={outputs}  -> {status}")
