import torch
from PIL import Image

from goruntu_tanima.invoice import check
from goruntu_tanima.model import cnn
from goruntu_tanima.predict import preprocess


def test_cnn_outputs_ten_scores():
    assert cnn().eval()(torch.zeros(2, 1, 28, 28)).shape == (2, 10)


def test_white_background_is_inverted():
    tensor = preprocess(Image.new("RGB", (100, 60), "white"))
    assert tensor.shape == (1, 1, 28, 28)
    assert tensor.max() == 0


def test_invoice_total_must_match_parts():
    assert check({"subtotal": 100, "vat": 20, "total": 120})["consistent"]
    assert not check({"subtotal": 100, "vat": 20, "total": 100})["consistent"]
