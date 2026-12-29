"""Sentetik ürün başlıkları. Gerçek hayatta bunlar ürün kataloğundan gelir."""

import random

# Her kategorinin son HELD_OUT ürünü eğitimde HİÇ kullanılmaz.
HELD_OUT = 2
PRODUCTS = {
    "elektronik": ["kulaklık", "telefon", "tablet", "klavye", "hoparlör", "şarj cihazı",
                   "monitör", "akıllı saat", "powerbank", "mikrofon"],
    "giyim": ["kazak", "gömlek", "pantolon", "elbise", "mont", "tişört", "etek",
              "ceket", "hırka", "sweatshirt"],
    "ayakkabı": ["spor ayakkabı", "bot", "sandalet", "terlik", "topuklu ayakkabı",
                 "loafer", "sneaker", "çizme", "babet", "krampon"],
    "ev-mutfak": ["tava", "tencere", "çaydanlık", "nevresim takımı", "havlu", "bardak seti",
                  "bıçak seti", "yastık", "kahve makinesi", "saklama kabı"],
    "kozmetik": ["ruj", "parfüm", "şampuan", "yüz kremi", "maskara", "fondöten", "oje",
                 "güneş kremi", "serum", "saç maskesi"],
}
BRANDS = ["Nova", "Arda", "Lina", "Volt", "Mira", "Atlas", "Peri", "Kuzey"]
EXTRAS = ["siyah", "beyaz", "mavi", "yeni sezon", "2'li", "orijinal", "indirimli",
          "kadın", "erkek", "premium", "hediyelik"]
ASCII = str.maketrans("çğıöşü", "cgiosu")


def title(product: str, rng: random.Random) -> str:
    words = [product, *rng.sample(EXTRAS, rng.randint(0, 3))]
    rng.shuffle(words)
    if rng.random() < 0.7:
        words.insert(0, rng.choice(BRANDS))
    text = " ".join(words)
    if rng.random() < 0.2:  # Türkçe karaktersiz yazılmış başlık
        text = text.translate(ASCII)
    if rng.random() < 0.2:
        text = text.upper()
    return text


def generate(per_product: int = 60, seed: int = 0):
    """(eğitim, tanıdık ürünlerle test, hiç görülmemiş ürünlerle test)."""
    rng = random.Random(seed)
    train, known, unseen = [], [], []
    for label, products in enumerate(PRODUCTS.values()):
        for index, product in enumerate(products):
            rows = [(title(product, rng), label) for _ in range(per_product)]
            if index >= len(products) - HELD_OUT:
                unseen += rows
            else:
                cut = int(0.8 * per_product)
                train += rows[:cut]
                known += rows[cut:]
    return train, known, unseen
