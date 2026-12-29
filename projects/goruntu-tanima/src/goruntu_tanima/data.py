"""Fashion-MNIST (10 giysi türü, 28x28 gri görüntü)."""

from pathlib import Path

import torch
from torchvision import datasets

PROJECT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT / "data"
ARTIFACTS = PROJECT / "artifacts"
CLASSES = [
    "tişört",
    "pantolon",
    "kazak",
    "elbise",
    "mont",
    "sandalet",
    "gömlek",
    "spor ayakkabı",
    "çanta",
    "bot",
]


def load(train: bool) -> tuple[torch.Tensor, torch.Tensor]:
    dataset = datasets.FashionMNIST(str(DATA_DIR), train=train, download=True)
    return dataset.data.unsqueeze(1).float() / 255, dataset.targets
