# Nöron ve sinir ağı

## Tek nöron

Nöron, girdileri **ağırlıklarla** çarpıp toplar, bir **sapma (bias)** ekler ve sonucu bir **aktivasyon fonksiyonundan** geçirir.

```mermaid
flowchart LR
  x1((x1)) -- w1 --> S["Σ x·w + b"]
  x2((x2)) -- w2 --> S
  S --> F[aktivasyon] --> y((çıktı))
```

```python
def neuron(x, w, b):
    return int(x @ w + b > 0)  # eşik aktivasyonu
```

Ağırlık, o girdinin ne kadar önemli olduğunu söyler. Öğrenme, doğru ağırlıkları bulmaktır.

## Tek nöronun sınırı

Tek nöron veriyi ancak **düz bir çizgiyle** ikiye ayırabilir. AND ve OR böyle ayrılır; XOR ayrılamaz. [Lab 01](../../labs/01-perceptron/README.md) bunu gösterir.

## Sinir ağı

Nöronları katman katman dizince eğri sınırlar çizilebilir.

```mermaid
flowchart LR
  subgraph Girdi
    i1((x1))
    i2((x2))
  end
  subgraph Gizli katman
    h1((h1))
    h2((h2))
    h3((h3))
  end
  i1 --> h1 & h2 & h3
  i2 --> h1 & h2 & h3
  h1 & h2 & h3 --> o((çıktı))
```

Aktivasyon şart: araya doğrusal olmayan bir fonksiyon koymazsan, kaç katman eklersen ekle sonuç yine tek bir doğrusal işlem olur.

| Aktivasyon | Çıktı aralığı | Tipik yeri |
|------------|---------------|------------|
| ReLU: `max(0, z)` | 0 … ∞ | Gizli katmanlar |
| tanh | -1 … 1 | Küçük ağlar |
| sigmoid | 0 … 1 | İki sınıflı çıktı |
| softmax | toplamı 1 | Çok sınıflı çıktı |

## Alıştırma

2 girdi, 16 gizli nöron, 1 çıktılı ağda kaç parametre var? Elle hesapla, sonra [Lab 02](../../labs/02-sinir-agi-numpy/README.md) içindeki `init_params` ile karşılaştır.
(Cevap: 2×16 + 16 + 16×1 + 1 = 65)
