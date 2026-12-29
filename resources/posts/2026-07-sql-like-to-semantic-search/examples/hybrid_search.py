"""Anahtar kelime, anlamsal ve hibrit arama. Ollama'da bge-m3 gerekir."""

import json
import math
import urllib.request

URUNLER = [
    "Geliştirici dizüstü bilgisayarı, 32 GB RAM, hızlı işlemci",
    "Ofis için hafif notebook, uzun pil ömrü",
    "Dizüstü bilgisayar şarj aleti",
    "Dizüstü bilgisayar çantası",
    "Mekanik klavye, SKU KB-204",
    "Kablosuz kulaklık",
]


def embed(metinler):
    istek = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed",
        json.dumps({"model": "bge-m3", "input": metinler}).encode(),
        {"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(istek, timeout=120) as yanit:
        return json.load(yanit)["embeddings"]


def benzerlik(a, b):
    ic = sum(x * y for x, y in zip(a, b))
    return ic / (math.hypot(*a) * math.hypot(*b))


def anahtar(sorgu):
    """Ortak kelime sayısına göre sırala; hiç eşleşmeyeni alma."""
    kelimeler = sorgu.lower().split()
    puan = {i: sum(k in u.lower() for k in kelimeler) for i, u in enumerate(URUNLER)}
    return sorted((i for i in puan if puan[i]), key=lambda i: -puan[i])


def anlamsal(sorgu, vektorler):
    q = embed([sorgu])[0]
    return sorted(range(len(URUNLER)), key=lambda i: -benzerlik(q, vektorler[i]))


def hibrit(*siralamalar, k=60):
    """Reciprocal Rank Fusion: skorları değil sıraları birleştirir."""
    puan = {}
    for siralama in siralamalar:
        for sira, i in enumerate(siralama, 1):
            puan[i] = puan.get(i, 0) + 1 / (k + sira)
    return sorted(puan, key=lambda i: -puan[i])


if __name__ == "__main__":
    vektorler = embed(URUNLER)
    for sorgu in ["kod yazmak için laptop", "KB-204"]:
        k = anahtar(sorgu)
        a = anlamsal(sorgu, vektorler)
        print(f"\nSorgu: {sorgu}")
        for ad, sonuc in [("anahtar", k), ("anlamsal", a), ("hibrit", hibrit(k, a))]:
            metin = " | ".join(URUNLER[i] for i in sonuc[:3]) or "sonuç yok"
            print(f"  {ad:8}: {metin}")
