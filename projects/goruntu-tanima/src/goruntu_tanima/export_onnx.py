"""Eğitilmiş CNN'i ONNX'e aktarır; C# ve Rust aynı modeli çalıştırabilsin.

Ayrıca bir test resmi (sample.bin) ve Python'un bulduğu skorları (expected.txt) yazar.
"""

import torch

from goruntu_tanima.data import ARTIFACTS, load
from goruntu_tanima.predict import _model


def main() -> None:
    model = _model()
    images, labels = load(train=False)
    sample = images[:1]
    torch.onnx.export(
        model,
        (sample,),
        ARTIFACTS / "cnn.onnx",
        input_names=["image"],
        output_names=["logits"],
        dynamo=False,
    )
    sample.numpy().astype("<f4").tofile(ARTIFACTS / "sample.bin")
    with torch.no_grad():
        logits = model(sample)[0]
    (ARTIFACTS / "expected.txt").write_text(
        " ".join(f"{v:.4f}" for v in logits.tolist()), encoding="utf-8"
    )
    print(f"cnn.onnx yazıldı. Python tahmini: {int(logits.argmax())}, doğru: {int(labels[0])}")


if __name__ == "__main__":
    main()
