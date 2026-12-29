# 003: "Bunu alan şunu da aldı"

**E-ticaret sorusu:** Sepette çadır ve termos var. Ne önerelim?

```mermaid
flowchart LR
  A[sepetler] --> B[train.py<br/>ürün vektörleri öğrenir] --> C[[recommender.onnx]]
  D[sepetteki ürün numaraları] --> C --> E[en iyi 3 ürün + puan]
```

## Çalıştır (depo kökünden)

```bash
uv run python workspaces/examples/003-urun-onerisi/python/train.py
dotnet run --project workspaces/examples/003-urun-onerisi/csharp -- çadır termos
cargo run --release --manifest-path workspaces/examples/003-urun-onerisi/rust/Cargo.toml -- klavye
```

## Fikir: embedding'i kendin eğit

Her ürüne 16 sayılık bir vektör verilir. Eğitimde sepetten bir ürün gizlenir ve kalanlardan tahmin edilir. Birlikte alınan ürünlerin vektörleri zamanla birbirine yaklaşır ([embedding](../../../docs/02-dil-modelleri/02-embedding.md)).

Eğitimden sonra öğrenilen yakınlıklar:

| Ürün | Vektörü en yakın olanlar |
|------|--------------------------|
| çadır | kamp ocağı, termos, uyku tulumu |
| biberon | pişik kremi, mama önlüğü, emzik |
| klavye | kulaklık, laptop standı, monitör |

Modele kategori bilgisi hiç verilmedi; bunları yalnızca sepetlerden çıkardı.

### Küçük bir tasarım kararı, büyük fark

Puan, sepet vektörü ile **aynı ürün tablosunun** çarpımıdır (weight tying). İlk denemede çıkış için ayrı bir katman vardı: öneriler benzer isabetteydi ama "çadıra en yakın" olarak `mama önlüğü` çıkıyordu. Vektörleri başka işte (benzer ürün listesi) kullanacaksan modelin onları anlamlı olmaya zorlaması gerekir.

## Modelin içindeki iş kuralı

"Sepettekini tekrar önerme" kuralı ve ilk 3'ü seçme ONNX modelinin içindedir. C# ve Rust yalnızca ürün numarası verir: [RecommenderModel.cs](csharp/RecommenderModel.cs), [model.rs](rust/src/model.rs).

## Sonuçlar

Sepetten gizlenen ürün ilk 3 öneride mi (hit@3):

| Yöntem | hit@3 |
|--------|-------|
| En çok satanları öner | %11.9 |
| Birlikte satın alma sayımı | %75.9 |
| Sinir ağı (embedding) | %76.6 |

**Ne öğrendik?** Basit sayım, sinir ağıyla neredeyse aynı. Küçük katalogda **sayımla başla** (SQL ile bile yapılır). Embedding, on binlerce ürün olduğunda ve benzer ürün araması gerektiğinde değer kazanır.

## Gerçek mağazada

- Veri sentetiktir: temaları biz tanımladık.
- **Yeni ürün sorunu (cold start):** hiç satılmamış ürünün anlamlı vektörü yoktur.
- Boş sepette model popülerliğe benzer bir öneri verir; ayrı bir "çok satanlar" listesi daha açık olur.
- 20'den uzun sepet kesilir; kesilen ürünler yeniden önerilebilir.
- Stokta olmayanları uygulama tarafında ele.
- Ürün listesi değişince model yeniden eğitilmeli; `catalog.json` ile `.onnx` birlikte dağıtılmalı.

## Alıştırma

1. `data.py` içine yeni bir tema ekle ve yeniden eğit.
2. `MAX_BASKET` değerini 3 yap; uzun sepette ne oluyor?
3. Sayım yöntemini C#'ta, model kullanmadan yaz ve sonuçları karşılaştır.
