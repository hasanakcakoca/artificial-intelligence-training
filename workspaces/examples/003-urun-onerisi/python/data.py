"""Sentetik sepetler. Gerçek hayatta bunlar sipariş kalemleri tablosundan gelir."""

import random

THEMES = {
    "kamp": ["çadır", "uyku tulumu", "kamp ocağı", "el feneri", "termos", "mat"],
    "kahve": ["kahve makinesi", "filtre kahve", "kahve değirmeni", "kupa", "süt köpürtücü"],
    "bebek": ["bebek bezi", "ıslak mendil", "biberon", "mama önlüğü", "emzik", "pişik kremi"],
    "ofis": ["klavye", "fare", "monitör", "laptop standı", "webcam", "kulaklık"],
    "spor": ["yoga matı", "dambıl", "direnç bandı", "matara", "spor havlusu"],
    "mutfak": ["tava", "tencere", "bıçak seti", "kesme tahtası", "spatula", "saklama kabı"],
}
# 0 "boş yer" demek; gerçek ürünler 1'den başlar.
PRODUCTS = ["(boş)"] + [p for products in THEMES.values() for p in products]
MAX_BASKET = 20


def generate(count: int = 8000, seed: int = 0) -> list[list[int]]:
    """Her sepet bir temadan 2-4 ürün alır; bazen araya alakasız ürün karışır."""
    rng = random.Random(seed)
    ids = {name: i for i, name in enumerate(PRODUCTS)}
    baskets = []
    for _ in range(count):
        theme = THEMES[rng.choice(list(THEMES))]
        basket = {ids[name] for name in rng.sample(theme, rng.randint(2, 4))}
        if rng.random() < 0.25:
            basket.add(rng.randrange(1, len(PRODUCTS)))
        baskets.append(rng.sample(sorted(basket), len(basket)))
    return baskets
