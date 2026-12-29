"""Transfer learning: hazır bir modeli kendi resim sınıflarına uyarlar.

Klasör düzeni:  <klasör>/<sınıf adı>/*.png|jpg
Kullanım:       uv run python -m goruntu_tanima.transfer [klasör]
Klasör verilmezse örnek olarak daire/kare/üçgen resimleri üretilir.
"""

import random
import sys
from pathlib import Path

import torch
from PIL import Image, ImageDraw
from torch import nn
from torchvision import datasets, models

from goruntu_tanima.data import ARTIFACTS, DATA_DIR
from goruntu_tanima.train import DEVICE, accuracy, fit


def make_shapes(root: Path, per_class: int = 40, seed: int = 0) -> Path:
    rng = random.Random(seed)
    for name in ("daire", "kare", "ucgen"):
        (root / name).mkdir(parents=True, exist_ok=True)
        for i in range(per_class):
            image = Image.new("RGB", (128, 128), tuple(rng.randint(180, 255) for _ in range(3)))
            draw = ImageDraw.Draw(image)
            size = rng.randint(40, 90)
            left, top = rng.randint(5, 123 - size), rng.randint(5, 123 - size)
            box = (left, top, left + size, top + size)
            color = tuple(rng.randint(0, 140) for _ in range(3))
            if name == "daire":
                draw.ellipse(box, fill=color)
            elif name == "kare":
                draw.rectangle(box, fill=color)
            else:
                draw.polygon([(left + size / 2, top), box[2:], (left, top + size)], fill=color)
            image.save(root / name / f"{i:03}.png")
    return root


@torch.no_grad()
def extract(backbone: nn.Module, dataset) -> tuple[torch.Tensor, torch.Tensor]:
    loader = torch.utils.data.DataLoader(dataset, batch_size=64)
    pairs = [(backbone(x.to(DEVICE)).cpu(), y) for x, y in loader]
    return torch.cat([p[0] for p in pairs]), torch.cat([p[1] for p in pairs])


def main() -> None:
    torch.manual_seed(0)
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else make_shapes(DATA_DIR / "shapes")
    weights = models.MobileNet_V3_Small_Weights.DEFAULT
    dataset = datasets.ImageFolder(root, transform=weights.transforms())

    backbone = models.mobilenet_v3_small(weights=weights)
    backbone.classifier = nn.Identity()  # son katmanı at, özellik çıkarıcı kalsın
    features, labels = extract(backbone.to(DEVICE).eval(), dataset)

    order = torch.randperm(len(labels))
    split = int(0.8 * len(labels))
    train, test = order[:split], order[split:]
    head = fit(
        nn.Linear(features.shape[1], len(dataset.classes)),
        features[train],
        labels[train],
        epochs=15,
        batch=16,
    )
    print(f"sınıflar: {dataset.classes}")
    print(f"test doğruluğu ({len(test)} resim): {accuracy(head, features[test], labels[test]):.1%}")
    ARTIFACTS.mkdir(exist_ok=True)
    torch.save({"classes": dataset.classes, "head": head.state_dict()}, ARTIFACTS / "transfer.pt")


if __name__ == "__main__":
    main()
