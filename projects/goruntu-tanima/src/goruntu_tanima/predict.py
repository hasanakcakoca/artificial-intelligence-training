"""Kullanım: uv run python -m goruntu_tanima.predict resim.png"""

import io
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageOps

from goruntu_tanima.data import CLASSES
from goruntu_tanima.model import cnn
from goruntu_tanima.train import MODEL_FILE


@lru_cache
def _model():
    if not MODEL_FILE.exists():
        raise FileNotFoundError("Model yok. Önce: python -m goruntu_tanima.train")
    model = cnn()
    model.load_state_dict(torch.load(MODEL_FILE, map_location="cpu", weights_only=True))
    return model.eval()


def preprocess(image: Image.Image) -> torch.Tensor:
    """Fashion-MNIST gibi: gri, siyah zemin, 28x28."""
    gray = ImageOps.exif_transpose(image).convert("L")
    if np.asarray(gray)[0].mean() > 127:  # açık zemin ise renkleri ters çevir
        gray = ImageOps.invert(gray)
    gray = ImageOps.pad(gray, (28, 28), color=0)
    return torch.from_numpy(np.asarray(gray, dtype=np.float32) / 255)[None, None]


@torch.no_grad()
def predict(content: bytes) -> dict:
    scores = _model()(preprocess(Image.open(io.BytesIO(content)))).softmax(1)[0]
    best = int(scores.argmax())
    return {"label": CLASSES[best], "confidence": float(scores[best])}


if __name__ == "__main__":
    print(predict(Path(sys.argv[1]).read_bytes()))
