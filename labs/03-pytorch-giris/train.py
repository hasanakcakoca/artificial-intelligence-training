"""02 numaralı lab'daki ağın aynısı, PyTorch ile. Geri yayılımı kütüphane yapar."""

import sys
from pathlib import Path

import torch
from torch import nn

sys.path.append(str(Path(__file__).resolve().parents[1] / "02-sinir-agi-numpy"))
from network import make_moons  # noqa: E402


def main() -> None:
    torch.manual_seed(0)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("cihaz:", torch.cuda.get_device_name(0) if device == "cuda" else "CPU")

    points, labels = make_moons()
    x = torch.tensor(points, dtype=torch.float32, device=device)
    y = torch.tensor(labels, dtype=torch.float32, device=device)
    x_train, y_train, x_test, y_test = x[:300], y[:300], x[300:], y[300:]

    model = nn.Sequential(nn.Linear(2, 16), nn.Tanh(), nn.Linear(16, 1)).to(device)
    loss_fn = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.02)

    for step in range(1001):
        loss = loss_fn(model(x_train), y_train)
        optimizer.zero_grad()
        loss.backward()  # geri yayılım: tek satır
        optimizer.step()
        if step % 200 == 0:
            print(f"adım {step:5}  kayıp={loss.item():.4f}")

    model.eval()
    with torch.no_grad():
        acc = ((model(x_test) > 0) == y_test.bool()).float().mean().item()
    print(f"test doğruluğu  : {acc:.1%}")


if __name__ == "__main__":
    main()
