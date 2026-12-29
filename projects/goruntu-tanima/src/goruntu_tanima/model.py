from torch import nn


def linear() -> nn.Module:
    """Temel model: piksellerden doğrudan sınıfa."""
    return nn.Sequential(nn.Flatten(), nn.Linear(28 * 28, 10))


def cnn() -> nn.Module:
    """Evrişimli ağ: kenar ve doku gibi yerel desenleri öğrenir."""
    return nn.Sequential(
        nn.Conv2d(1, 32, 3, padding=1),
        nn.BatchNorm2d(32),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3, padding=1),
        nn.BatchNorm2d(64),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Linear(64 * 7 * 7, 128),
        nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(128, 10),
    )
