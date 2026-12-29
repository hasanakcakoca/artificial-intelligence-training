"""Sentetik Türkçe destek talepleri.

Test verisi, eğitimde HİÇ görülmeyen cümle kalıplarından üretilir. Aksi halde model
kalıpları ezberler ve skor yanıltıcı biçimde %100 çıkar.
"""

import random
from pathlib import Path

import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT / "data"

# Her kategorinin son TEST_TEMPLATES kalıbı yalnızca testte kullanılır.
TEST_TEMPLATES = 3
TEMPLATES = {
    "fatura": [
        "{ay} ayı faturam hatalı gelmiş",
        "faturada iki kez ücret yansıtılmış",
        "e-faturamı nereden indirebilirim",
        "kartımdan fazla para çekilmiş, fatura tutarı farklı",
        "fatura bilgilerimdeki vergi numarasını güncellemek istiyorum",
        "bu ayki tutar neden bu kadar yüksek",
        "{ay} için kesilen belgeyi muhasebeye göndermem gerekiyor",
        "ödemem iki defa alınmış görünüyor",
        "şirket adına kesim yapılmasını istiyorum",
    ],
    "kargo": [
        "siparişim hâlâ kargoya verilmedi",
        "kargo takip numaram çalışmıyor",
        "paketim {gun} gündür dağıtım merkezinde bekliyor",
        "teslimat adresimi değiştirmek istiyorum",
        "kurye gelmediği halde teslim edildi görünüyor",
        "siparişim ne zaman elime ulaşır",
        "koli yanlış şubeye gitmiş",
        "gönderim neden bu kadar gecikti",
        "evde yoktum, ürünü komşuya bırakabilir misiniz",
    ],
    "teknik": [
        "uygulama açılır açılmaz kapanıyor",
        "ödeme sayfası hata veriyor",
        "site çok yavaş çalışıyor",
        "butona basınca hiçbir şey olmuyor",
        "güncellemeden sonra ekran beyaz kalıyor",
        "sepete ürün ekleyemiyorum, hata kodu {gun}",
        "mobil sürüm sürekli donuyor",
        "arama kutusu sonuç getirmiyor",
        "raporu dışa aktarırken sistem çöküyor",
    ],
    "iade": [
        "ürünü iade etmek istiyorum",
        "yanlış beden gelmiş, değişim yapabilir miyim",
        "gelen ürün kırık, paramı geri istiyorum",
        "iade kodu nasıl alırım",
        "{gun} gün önce geri gönderdim, ücret hâlâ yatmadı",
        "beğenmedim, geri yollamak istiyorum",
        "kusurlu çıktı, yenisiyle değiştirin",
        "siparişi iptal edip paramı geri alabilir miyim",
        "kutudan farklı renk çıktı",
    ],
    "hesap": [
        "şifremi unuttum",
        "hesabıma giriş yapamıyorum",
        "e-posta adresimi nasıl değiştiririm",
        "hesabımı silmek istiyorum",
        "doğrulama kodu telefonuma gelmiyor",
        "üyeliğim askıya alınmış",
        "profilimdeki telefon numarası eski",
        "başkası hesabıma girmiş olabilir",
        "iki adımlı doğrulamayı açmak istiyorum",
    ],
}
PREFIXES = ["", "merhaba ", "iyi günler, ", "acil: ", "selam, ", "lütfen yardım, "]
SUFFIXES = ["", ".", " yardımcı olur musunuz?", " dönüş bekliyorum.", " teşekkürler"]
MONTHS = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran"]
ASCII = str.maketrans("çğıöşüâ", "cgiosua")


def _noisy(text: str, rng: random.Random) -> str:
    if rng.random() < 0.25:  # Türkçe karakter kullanmadan yazanlar
        text = text.translate(ASCII)
    if rng.random() < 0.15 and len(text) > 8:  # harf yutma
        i = rng.randrange(1, len(text) - 1)
        text = text[:i] + text[i + 1 :]
    return text


def generate(per_template: int = 20, seed: int = 0) -> tuple[pd.DataFrame, pd.DataFrame]:
    rng = random.Random(seed)
    train, test = [], []
    for label, templates in TEMPLATES.items():
        for index, template in enumerate(templates):
            rows = test if index >= len(templates) - TEST_TEMPLATES else train
            for _ in range(per_template):
                body = template.format(ay=rng.choice(MONTHS), gun=rng.randint(2, 15))
                text = rng.choice(PREFIXES) + body + rng.choice(SUFFIXES)
                rows.append({"text": _noisy(text, rng), "label": label})
    return pd.DataFrame(train), pd.DataFrame(test)


def load() -> tuple[pd.DataFrame, pd.DataFrame]:
    """data/train.csv ve data/test.csv (sütunlar: text,label). Yoksa üretilir."""
    train_path, test_path = DATA_DIR / "train.csv", DATA_DIR / "test.csv"
    if not (train_path.exists() and test_path.exists()):
        DATA_DIR.mkdir(exist_ok=True)
        train, test = generate()
        train.to_csv(train_path, index=False)
        test.to_csv(test_path, index=False)
    return pd.read_csv(train_path), pd.read_csv(test_path)
