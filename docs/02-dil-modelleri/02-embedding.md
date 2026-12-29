# Embedding: anlamı sayılarla temsil etmek

Embedding, bir metni sayı listesine (vektöre) çevirir. Anlamca yakın metinlerin vektörleri de birbirine yakın olur.

```mermaid
flowchart LR
  A["paketim nerede"] --> M[embedding modeli] --> V1["[0.12, -0.40, …]"]
  B["kargom gelmedi"] --> M --> V2["[0.10, -0.38, …]"]
  C["şifremi unuttum"] --> M --> V3["[-0.51, 0.22, …]"]
```

Yakınlık **kosinüs benzerliği** ile ölçülür: 1'e yaklaştıkça benzer.

```python
from ortak.ollama import embed

v = embed(["paketim nerede", "kargom gelmedi", "şifremi unuttum"])
print(v.shape)  # (3, 1024)  -> bge-m3
print(v @ v[0])  # vektörler birim uzunlukta: iç çarpım = kosinüs
```

`uv run python` ile çalıştır (Ollama açık olmalı).

## Ne işe yarar?

- Anlamsal arama ([RAG](04-rag.md))
- Az örnekle sınıflandırma ([metin sınıflandırma](../../projects/metin-siniflandirma/README.md))
- Benzer ürün / tekrar eden talep bulma

Kelime eşleştirmenin (TF-IDF) aksine, ortak kelimesi olmayan "paketim nerede" ile "kargom gelmedi" ilişkilendirilebilir.

## Alıştırma

Beş cümlelik bir liste yap, bir sorguya en yakın iki tanesini `np.argsort` ile bul.
