"""Gizli katmanlı sinir ağı: ileri yayılım, geri yayılım ve gradient descent elle."""

import numpy as np


def make_moons(n: int = 400, noise: float = 0.15, seed: int = 0):
    """İç içe geçmiş iki yarım ay: düz bir çizgiyle ayrılamayan veri."""
    rng = np.random.default_rng(seed)
    angle = rng.uniform(0, np.pi, n)
    labels = rng.integers(0, 2, n)
    x = np.where(labels == 0, np.cos(angle), 1 - np.cos(angle))
    y = np.where(labels == 0, np.sin(angle), 0.5 - np.sin(angle))
    points = np.column_stack([x, y]) + rng.normal(0, noise, (n, 2))
    return points, labels.reshape(-1, 1).astype(float)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def init_params(hidden: int, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    return {
        "w1": rng.normal(0, 1, (2, hidden)),
        "b1": np.zeros(hidden),
        "w2": rng.normal(0, 1, (hidden, 1)),
        "b2": np.zeros(1),
    }


def forward(p: dict, x: np.ndarray):
    hidden = np.tanh(x @ p["w1"] + p["b1"])
    output = sigmoid(hidden @ p["w2"] + p["b2"])
    return hidden, output


def loss(p: dict, x: np.ndarray, y: np.ndarray) -> float:
    """Binary cross-entropy: tahmin ne kadar yanlışsa o kadar büyük."""
    out = np.clip(forward(p, x)[1], 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(out) + (1 - y) * np.log(1 - out)))


def gradients(p: dict, x: np.ndarray, y: np.ndarray) -> dict:
    """Zincir kuralı: hatayı çıkıştan girişe doğru geri taşı."""
    hidden, output = forward(p, x)
    d_out = (output - y) / len(x)
    d_hidden = (d_out @ p["w2"].T) * (1 - hidden**2)
    return {
        "w1": x.T @ d_hidden,
        "b1": d_hidden.sum(axis=0),
        "w2": hidden.T @ d_out,
        "b2": d_out.sum(axis=0),
    }


def accuracy(p: dict, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((forward(p, x)[1] > 0.5) == y))


def train(x, y, hidden: int = 16, steps: int = 3000, lr: float = 0.5, log_every: int = 0):
    params = init_params(hidden)
    for step in range(steps + 1):
        if log_every and step % log_every == 0:
            print(f"adım {step:5}  kayıp={loss(params, x, y):.4f}")
        for name, grad in gradients(params, x, y).items():
            params[name] -= lr * grad
    return params


if __name__ == "__main__":
    x, y = make_moons()
    x_train, y_train, x_test, y_test = x[:300], y[:300], x[300:], y[300:]
    params = train(x_train, y_train, log_every=500)
    print(f"eğitim doğruluğu: {accuracy(params, x_train, y_train):.1%}")
    print(f"test doğruluğu  : {accuracy(params, x_test, y_test):.1%}")
    for hidden in (1, 2, 16):
        p = train(x_train, y_train, hidden=hidden)
        print(f"gizli nöron={hidden:2} -> test doğruluğu {accuracy(p, x_test, y_test):.1%}")
