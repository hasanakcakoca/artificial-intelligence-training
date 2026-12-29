"""Fatura okuma: yerel görsel dil modeliyle resimden yapılandırılmış veri.

Kullanım: uv run python -m goruntu_tanima.invoice [resim.png]
Resim verilmezse sentetik bir fatura üretilir ve sonuç doğrusuyla karşılaştırılır.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from goruntu_tanima.data import DATA_DIR
from ortak import config
from ortak.ollama import chat

SCHEMA = {
    "type": "object",
    "properties": {
        "invoice_no": {"type": "string"},
        "date": {"type": "string", "description": "GG.AA.YYYY"},
        "seller": {"type": "string"},
        "subtotal": {"type": "number", "description": "KDV hariç ara toplam"},
        "vat": {"type": "number", "description": "KDV tutarı"},
        "total": {"type": "number", "description": "KDV dahil GENEL TOPLAM"},
    },
    "required": ["invoice_no", "date", "seller", "subtotal", "vat", "total"],
}
SAMPLE = {
    "invoice_no": "FTR-2026-00417",
    "date": "14.03.2026",
    "seller": "Örnek Kırtasiye Ltd. Şti.",
    "total": 1494.0,
}


def make_sample(path: Path) -> Path:
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except OSError:
        font = ImageFont.load_default(24)
    lines = [
        SAMPLE["seller"],
        "",
        f"Fatura No : {SAMPLE['invoice_no']}",
        f"Tarih     : {SAMPLE['date']}",
        "",
        "A4 kağıt      10 adet x 95,00 = 950,00",
        "Toner          1 adet x 295,00 = 295,00",
        "",
        "Ara toplam : 1.245,00 TL",
        "KDV %20    :   249,00 TL",
        "GENEL TOPLAM : 1.494,00 TL",
    ]
    image = Image.new("RGB", (700, 560), "white")
    draw = ImageDraw.Draw(image)
    for i, line in enumerate(lines):
        draw.text((40, 40 + i * 42), line, fill="black", font=font)
    path.parent.mkdir(exist_ok=True)
    image.save(path)
    return path


def check(data: dict) -> dict:
    """Model rakamları karıştırabilir: ara toplam + KDV = genel toplam olmalı."""
    for key in ("subtotal", "vat", "total"):
        data[key] = round(float(data[key]), 2)
    data["consistent"] = abs(data["subtotal"] + data["vat"] - data["total"]) < 0.01
    return data


def read_invoice(content: bytes) -> dict:
    answer = chat(
        "Bu faturadaki bilgileri JSON olarak çıkar. Tutarlar Türk biçimindedir (1.234,50). "
        "subtotal = ara toplam, vat = KDV tutarı, total = en alttaki KDV dahil genel toplam.",
        model=config.VISION_MODEL,
        image=content,
        schema=SCHEMA,
    )
    return check(json.loads(answer))


def main() -> None:
    sample = len(sys.argv) < 2
    path = make_sample(DATA_DIR / "sample_invoice.png") if sample else Path(sys.argv[1])
    result = read_invoice(path.read_bytes())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if sample:
        for key, expected in SAMPLE.items():
            mark = "✓" if result.get(key) == expected else "✗"
            print(f"{mark} {key}: beklenen={expected}")


if __name__ == "__main__":
    main()
