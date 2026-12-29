# Lab 02: Sinir ağı, sıfırdan

Kütüphanesiz ileri yayılım, geri yayılım ve gradient descent. Veri: iç içe geçmiş iki yarım ay. Teori: [Eğitim ve gradient descent](../../docs/01-temeller/03-egitim-ve-gradient-descent.md).

```bash
uv run python labs/02-sinir-agi-numpy/network.py
```

Bu depoda alınan sonuç:

| Gizli nöron | Test doğruluğu |
|-------------|----------------|
| 1 | %88 |
| 2 | %88 |
| 16 | %99 |

Kayıp 0.98'den 0.006'ya iner. Az nöron yeterince eğri bir sınır çizemez (underfitting).

## Kodda nereye bakmalı

`forward` → `loss` → `gradients` → `train` içindeki `params[name] -= lr * grad`. Bütün derin öğrenme bu döngünün büyütülmüş halidir.

## Alıştırma

1. `lr` değerini 0.01 ve 10 yap.
2. `noise=0.4` ile veri üret; eğitim ve test farkına bak.
3. `tanh` yerine ReLU yaz (türevini de değiştir).
