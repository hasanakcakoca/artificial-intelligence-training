"""Sentetik sipariş verisi: her satır bir sipariş, etiket "iade edildi mi?".

Gerçek hayatta bu satırlar sipariş veritabanından gelir.
"""

import numpy as np

# Sıra ÖNEMLİ: C# ve Rust girdiyi bu sırayla vermek zorunda.
FEATURES = [
    "price_tl",  # ürün fiyatı
    "discount_rate",  # indirim oranı (0 - 0.7)
    "delivery_days",  # teslimat süresi (gün)
    "past_return_rate",  # müşterinin geçmiş iade oranı (0 - 1)
    "is_sized",  # beden/numara seçilen ürün mü (0 / 1)
]


def generate(count: int = 20_000, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    price = rng.uniform(50, 3000, count)
    discount = rng.uniform(0, 0.7, count)
    delivery = rng.integers(1, 15, count).astype(float)
    past = rng.beta(1.5, 6, count)
    sized = rng.integers(0, 2, count).astype(float)

    # Verinin "gizli kuralı". Model bunu bilmiyor, örneklerden bulmaya çalışacak.
    score = (
        -3.6
        + 0.0004 * price
        + 1.2 * discount
        + 0.12 * delivery
        + 5.0 * past
        + 1.3 * sized
    )
    returned = rng.random(count) < 1 / (1 + np.exp(-score))  # şans payı: veri gürültülü

    x = np.column_stack([price, discount, delivery, past, sized]).astype(np.float32)
    return x, returned.astype(np.float32)
