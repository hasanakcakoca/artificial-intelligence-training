"""Mini GPT için sabit tohumlu, küçük bir Türkçe metin üretir."""

import random

SUBJECTS = ["ali", "ayşe", "mehmet", "zeynep", "öğretmen", "çocuk", "mühendis", "doktor"]
PLACES = ["evde", "okulda", "parkta", "ofiste", "bahçede", "kütüphanede"]
ACTIONS = [
    ("kitap", "okuyor"),
    ("çay", "içiyor"),
    ("kod", "yazıyor"),
    ("resim", "çiziyor"),
    ("yemek", "pişiriyor"),
    ("müzik", "dinliyor"),
]
TIMES = ["sabah", "öğlen", "akşam", "bugün", "yarın değil bugün"]


def build_corpus(lines: int = 6000, seed: int = 0) -> str:
    rng = random.Random(seed)
    sentences = []
    for _ in range(lines):
        obj, verb = rng.choice(ACTIONS)
        sentences.append(
            f"{rng.choice(TIMES)} {rng.choice(SUBJECTS)} {rng.choice(PLACES)} {obj} {verb}."
        )
    return "\n".join(sentences) + "\n"
