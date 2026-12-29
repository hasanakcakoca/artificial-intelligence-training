"""CNN'in hangi sınıfları karıştırdığını gösterir."""

import torch

from goruntu_tanima.data import CLASSES, load
from goruntu_tanima.predict import _model


@torch.no_grad()
def main() -> None:
    x, y = load(train=False)
    model = _model()
    predicted = torch.cat([model(part).argmax(1) for part in x.split(1000)])
    print(f"genel doğruluk: {(predicted == y).float().mean():.1%}")
    for index, name in enumerate(CLASSES):
        mask = y == index
        wrong = predicted[mask][predicted[mask] != index]
        confused = CLASSES[int(wrong.mode().values)] if len(wrong) else "-"
        score = (predicted[mask] == index).float().mean()
        print(f"{name:14} {score:6.1%}  en çok karışan: {confused}")


if __name__ == "__main__":
    main()
