"""Doğrusal temel modeli ve CNN'i eğitir, CNN'i kaydeder."""

import torch
from torch import nn

from goruntu_tanima.data import ARTIFACTS, load
from goruntu_tanima.model import cnn, linear

MODEL_FILE = ARTIFACTS / "cnn.pt"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def fit(model: nn.Module, x, y, epochs: int, batch: int = 256):
    model.to(DEVICE).train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-3)
    for epoch in range(1, epochs + 1):
        total = 0.0
        for index in torch.randperm(len(x)).split(batch):
            loss = nn.functional.cross_entropy(model(x[index].to(DEVICE)), y[index].to(DEVICE))
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total += loss.item() * len(index)
        print(f"  tur {epoch}: kayıp={total / len(x):.3f}")
    return model.eval()


@torch.no_grad()
def accuracy(model: nn.Module, x, y) -> float:
    predicted = torch.cat([model(part.to(DEVICE)).argmax(1).cpu() for part in x.split(1000)])
    return (predicted == y).float().mean().item()


def main() -> None:
    torch.manual_seed(0)
    train_x, train_y = load(train=True)
    test_x, test_y = load(train=False)
    for name, factory in (("doğrusal", linear), ("CNN", cnn)):
        print(name)
        model = fit(factory(), train_x, train_y, epochs=8)
        print(f"  test doğruluğu: {accuracy(model, test_x, test_y):.1%}")
    ARTIFACTS.mkdir(exist_ok=True)
    torch.save(model.state_dict(), MODEL_FILE)


if __name__ == "__main__":
    main()
