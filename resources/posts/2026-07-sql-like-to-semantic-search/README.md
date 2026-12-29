---
title: SQL LIKE'tan Anlamsal Aramaya
original_title: SQL LIKE to Semantic Search
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7478385209848045568"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7478385209848045568/
published_at: 2026-07
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [search, embedding, semantic-search, hybrid-search, dotnet]
status: draft
---

# SQL LIKE'tan Anlamsal Aramaya

## Kısa özet

**Anahtar kelime araması** harfleri, **anlamsal arama** anlamı eşleştirir. **Hibrit arama** ikisinin sıralamasını birleştirir. Paylaşımda kurs tanıtımı da var.

Görsel (yalnızca yerelde): [source.png](source.png)

## Karşılaştırma

| | Anahtar kelime | Anlamsal |
|---|----------------|----------|
| Nasıl | `LIKE` veya tam metin araması | Embedding ve vektör yakınlığı |
| Güçlü | Ürün kodu, sipariş no, tam ad | Eş anlamlı, doğal dille soru |
| Zayıf | Farklı kelimeyle aramada bulamaz | İlgisiz ama benzer görüneni getirebilir |
| Maliyet | Düşük | Vektör üretimi ve saklama |

```mermaid
flowchart LR
  S[Sorgu] --> K[Anahtar kelime sıralaması]
  S --> A[Anlamsal sıralama]
  K --> R[RRF ile birleştir]
  A --> R --> L[Sonuç listesi]
```

## Çalışan örnek

[examples/hybrid_search.py](examples/hybrid_search.py) üç yöntemi altı ürün üzerinde karşılaştırır. Ollama'da `bge-m3` gerekir.

```bash
uv run python examples/hybrid_search.py
```

## Denemede görülenler

| Sorgu | Geliştirici bilgisayarının anlamsal sırası |
|-------|--------------------------------------------|
| "kod yazmak için laptop" | **4.** (çanta ve şarj aletinin arkasında) |
| "yazılım geliştirme için güçlü bilgisayar" | **1.** |

`KB-204` sorgusunda ise üç yöntem de doğru ürünü ilk sıraya koydu.

**Ders:** Anlamsal arama sihir değil. Sonuç sorgunun ifadesine, ürün açıklamasına ve modele bağlı. İlk sorguda anahtar kelime araması da yalnızca "için" kelimesine takılıp ofis bilgisayarını getirdi; hibrit de durumu düzeltmedi.

**Neler denenebilir:** etkisiz kelimeleri ("için") ayıklamak, ürün açıklamalarını zenginleştirmek, kategori filtresi, ilk sonuçları yeniden sıralayan bir model. Hepsini gerçek sorgulardan oluşan bir test listesiyle ölç.

## .NET tarafında

```csharp
var sonuc = await db.Products
    .Where(p => p.Name.Contains(sorgu))   // SQL LIKE '%sorgu%'
    .Take(20)
    .ToListAsync();
```

Anlamsal taraf için vektörleri `pgvector` gibi bir depoda veya Azure AI Search'te tutabilirsin.

## Best practice

| Yap | Yapma |
|-----|-------|
| Gerçek sorgulardan test seti kur | Birkaç denemeye bakıp seçmek |
| Kod ve numara aramalarında tam eşleşmeyi koru | Her sorguyu yalnız vektörle aramak |
| Model değişince bütün vektörleri yeniden üret | Farklı modellerin vektörlerini karıştırmak |

**Kontrol listesi**

- [ ] hit@k ve MRR ölçülüyor
- [ ] Sonuçsuz sorgular izleniyor
- [ ] Yetki ve stok filtresi aramada uygulanıyor

## Görselle ilgili notlar

- **"Hybrid" diye gösterilen kod hibrit değil;** `useSemantic` ile iki yoldan birini seçiyor. Hibrit, ikisini birlikte çalıştırıp birleştirir.
- **`Contains` tam eşleşme değil,** metnin içinde geçme aramasıdır. "best laptop for coding" cümlesinin tamamını arayan sorgu, görseldeki şarj aleti ve çantayı da getirmez.
- **Ada göre sıralama alaka sıralaması değildir.**
- **Seçimi kullanıcıya bırakmak** çoğu kişi için gereksiz karardır; varsayılan olarak hibrit veya sorguya göre otomatik seçim düşün.
- **Çevrimdışı çalışmak** yalnızca anahtar kelimeye özgü değil; bu örnek yerel modelle anlamsal aramayı internetsiz yapıyor.
- Azure AI Search kod parçası sadeleştirilmiştir, olduğu gibi kopyalama.

## Kendini dene

1. Ürün açıklamasına "yazılım geliştiriciler için" ekle; sıra değişiyor mu?
2. `anahtar` fonksiyonundan "için" kelimesini ayıkla.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 9 | 2024 | R | ⚠️ eski veya değişti | Desteği 10 Kasım 2026'da bitti. .NET 10 LTS veya .NET 11 kullan |
| Görseldeki 'hybrid' kodu | - | K | ❌ hatalı | İki yoldan birini seçiyor; hibrit ikisini birleştirir |
| pgvector | 2021 | D | ✅ güncel |  |

**Bugün için best practice:** Kurs başlığındaki .NET 9 yerine .NET 10 veya 11; anahtar kelime ve vektörü birlikte çalıştırıp birleştir.

## Kaynaklar

Deney 2026-12-29'da çalıştırıldı; altı ürünlük bir örnek genel kalite hakkında sonuç vermez (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7478385209848045568/)
- İlgili: [Embedding dersi](../../../docs/02-dil-modelleri/02-embedding.md), [RAG, CAG, KAG](../2026-12-rag-vs-cag-vs-kag/README.md)
