---
title: Klasik RAG, Graph RAG ve Agentic RAG
original_title: Classic RAG vs Graph RAG vs Agentic RAG
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7461586468692652033"
source_url: https://www.linkedin.com/posts/rag-aicheatsheet-aicommunity-share-7461586468692652033-oNtp/
published_at: 2026-05
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [rag, graph-rag, agentic-rag, knowledge-graph, agent]
status: draft
---

# Klasik, Graph ve Agentic RAG

## Kısa özet

**Klasik RAG** benzer parçaları bulur. **Graph RAG** varlıklar arasındaki ilişkileri izler. **Agentic RAG** aramayı bir döngüye koyar: bulduğuna bakıp yeniden sorgular.

Görsel (yalnızca yerelde): [source.png](source.png)

İlgili: [RAG, CAG ve KAG](../2026-12-rag-vs-cag-vs-kag/README.md), [RAG sistemleri](../2026-06-dotnet-ai-roadmap/04-rag.md)

## Karşılaştırma

| | Klasik | Graph | Agentic |
|---|--------|-------|---------|
| Akış | Sorgu, vektör araması, LLM | Varlık çıkarma, graf, bağlı bağlam, LLM | Ajan, arama ve araçlar, öz değerlendirme, tekrar |
| Güçlü | Hızlı, ucuz, basit | İlişki soruları, izlenebilir yol | Çok adımlı ve dağınık bilgi |
| Zayıf | Zincirleme ilişkiyi kaçırabilir | Grafı kurmak ve güncel tutmak | Gecikme, maliyet, öngörülemezlik |
| Örnek kullanım | Destek botu, politika sorgusu | Dolandırıcılık, hukuki varlık ilişkisi | Araştırma, sözleşme analizi |

```mermaid
flowchart TB
  A{Cevap tek bir parçada mı?} -- Evet --> K[Klasik RAG]
  A -- Hayır --> B{İlişkiler belli ve tekrar tekrar soruluyor mu?}
  B -- Evet --> G[Graph RAG]
  B -- Hayır --> C[Agentic RAG]
```

Bu şema benim sadeleştirmem. Üçü birlikte de kullanılabilir: ajan, vektör aramasını ve grafı araç olarak çağırır.

## Örnek: zincirleme soru

Soru: **"Acme'nin gecikmesinden hangi siparişler etkilenir?"** Cevap tek bir cümlede yok: Acme → pil modülü → ürün → sipariş.

[examples/three_rags.py](examples/three_rags.py) (Ollama ve `bge-m3`):

```bash
uv run python examples/three_rags.py
```

| Yöntem | Modele giden bilgi | Bulunan siparişler |
|--------|--------------------|--------------------|
| Klasik, top-3 | Gecikme cümlesi ve iki ilgisiz politika | Hiçbiri |
| Graf | `Acme -> PM-7 -> Nova -> S-101`, `... Terra -> S-103` | S-101, S-103 |
| Ajan tarzı | 4 aramada 5 ilgili cümle | S-101, S-103 |

**Sonucu okurken dikkat**
- Graf **elle** yazıldı. Gerçek sistemde asıl zorluk onu metinden doğru çıkarmaktır.
- Ajan bölümünde model yok; sonraki aramayı basit kurallar seçiyor. Döngünün fikrini gösterir, gerçek bir ajanın başarısını değil.
- Klasik aramada `k` büyütülse eksik cümleler gelebilirdi. Sekiz cümlelik bir örnek genel sonuç vermez.
- Deneyde LLM cevabı üretilmedi; yalnızca getirilen bilgi karşılaştırıldı.

## Best practice

| Yap | Yapma |
|-----|-------|
| Klasik RAG ile taban kur ve zorlandığı soruları topla | Doğrudan graf veya ajanla başlamak |
| Graf kenarlarında kaynak belgeyi sakla | Kaynağı belli olmayan ilişki üretmek |
| Ajan döngüsüne adım, süre ve maliyet sınırı koy | "Emin olana kadar ara" demek |

**Kontrol listesi**

- [ ] Zincirleme sorular test listesinde ayrı işaretli
- [ ] Her yöntemde doğruluk, gecikme ve maliyet birlikte ölçülüyor
- [ ] Yetkisiz belge grafta ve aramada görünmüyor

## Görseldeki iddialar

| İddia | Durum |
|-------|-------|
| LazyGraphRAG "getirme maliyetini %0,1'e düşürür" | **Yanlış aktarılmış.** Microsoft'un yazısında %0,1, tam GraphRAG'a göre **indeksleme** maliyetidir |
| "Microsoft, 2025" | Yazı **25 Kasım 2024** tarihli; 2025'te editör notu eklenmiş |
| Klasik RAG "kullanımların %70'i" | Kaynak gösterilmemiş; doğrulanamadı |

**Öz değerlendirme** de garanti değildir: model kendi hatasını onaylayabilir.

## Kendini dene

1. `search(QUESTION, 3)` yerine `6` yaz; klasik arama siparişleri buluyor mu?
2. `GRAPH` listesinden bir kenarı sil; graf cevabı nasıl değişiyor, bunu nasıl fark edersin?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| RAG | 2020 | M | ✅ güncel |  |
| GraphRAG | 2024 | M | ✅ güncel |  |
| LazyGraphRAG | 2024 | R | ✅ güncel | %0,1 rakamı indeksleme maliyetidir |
| Görseldeki '%0,1 getirme maliyeti, 2025' iddiası | 2024 | R | ❌ hatalı | %0,1 indeksleme maliyeti; yazı Kasım 2024 |
| Görseldeki 'kullanımların %70'i' iddiası | - | G | ❔ doğrulanamadı | Kaynak gösterilmemiş |

**Bugün için best practice:** Klasik RAG ile ölç; graf veya ajanı yalnız ölçülen eksik için ekle.

## Kaynaklar

LazyGraphRAG iddiası resmi yazıdan 2026-12-29'da kontrol edildi; diğer açıklamalar genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/rag-aicheatsheet-aicommunity-share-7461586468692652033-oNtp/)
- [LazyGraphRAG (Microsoft Research)](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)
