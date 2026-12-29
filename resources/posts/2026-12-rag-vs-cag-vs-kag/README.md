---
title: RAG, CAG ve KAG Karşılaştırması
original_title: RAG vs CAG vs KAG
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7533958979958419456"
source_url: https://www.linkedin.com/posts/your-llm-doesnt-know-your-data-here-are-share-7533958979958419456-jXZ_/
published_at: 2026-12
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [rag, cag, kag, knowledge-graph, prompt-caching]
status: draft
---

# RAG, CAG ve KAG

## Kısa özet

Dil modeli senin verini bilmez. Bu veriyi ona vermenin üç yolu: **ara** (RAG), **önceden yükle** (CAG), **ilişkiler üzerinden akıl yürüt** (KAG).

Görsel (yalnızca yerelde): [source.png](source.png)

## Karşılaştırma

| | RAG | CAG | KAG |
|---|-----|-----|-----|
| Açılımı | Retrieval-Augmented Generation | Cache-Augmented Generation | Knowledge Augmented Generation |
| Uygun veri | Büyük, sık değişen | Küçük, pek değişmeyen | Varlıklar arası ilişkisi güçlü |
| Hazırlık | Parçala, vektörle, sakla | Belgeleri bağlama yükle, önbelleğe al | Bilgi grafiği kur |
| Soru anında | En yakın parçaları bul | Arama yok | Grafikte çok adımlı ilerle |
| Güçlü yanı | Ölçeklenir, güncellemesi kolay | Basit, arama gecikmesi ve arama hatası yok | Çok adımlı sorular, izlenebilirlik |
| Zayıf yanı | Yanlış parça gelebilir | Bağlam sınırı ve maliyeti | Grafiği kurmak ve güncel tutmak zahmetli |

## Hangisini seçmeli?

```mermaid
flowchart TB
  A{Bütün belgeler bağlama<br/>rahatça sığıyor ve seyrek mi değişiyor?}
  A -- Evet --> C[CAG]
  A -- Hayır --> B{Sorular ilişkileri birkaç adım<br/>takip etmeyi mi gerektiriyor?}
  B -- Hayır --> R[RAG]
  B -- Evet --> K[KAG veya GraphRAG]
```

Bu karar şeması benim sadeleştirmem; emin değilsen RAG ile başla ve ölç.

## Aynı soru, üç yol

Senaryo: destek ajanına "A-1042 siparişimdeki kulaklığı iade edebilir miyim?" diye soruluyor. Süreler ve kurallar uydurulmuştur.

### RAG

1. İade belgeleri önceden parçalanıp vektöre çevrilmiştir.
2. Soru da vektöre çevrilir, en yakın parçalar bulunur: "Elektronik ürünlerde iade süresi 14 gündür."
3. Parça prompt'a eklenir, model cevaplar.

```python
chunks = search(index, question, k=3)          # sözde kod
answer = llm(f"Kaynaklar:\n{chunks}\n\nSoru: {question}")
```

**Bu depoda çalışan örnek:** [doküman sohbet](../../../projects/dokuman-sohbet/README.md). Anlatım: [RAG dersi](../../../docs/02-dil-modelleri/04-rag.md)

### CAG

1. Bütün iade politikası bir kez modele okutulur.
2. Modelin ara hesaplamaları (KV cache) saklanır.
3. Her soruda bu önbellek yeniden kullanılır; arama yapılmaz.

```python
cache = model.prefill(all_policy_docs)         # sözde kod, bir kez
answer = model.generate(question, cache=cache)
```

Bulut API'lerindeki **prompt caching** benzer fikre dayanır: aynı uzun ön ek tekrar işlenmez.

### KAG

1. Belgelerden varlık ve ilişki çıkarılır:

```text
A-1042 --içerir--> Kulaklık --kategorisi--> Elektronik --iade süresi--> 14 gün
A-1042 --teslim tarihi--> 10 gün önce
```

2. Soru adımlara bölünür: ürünü bul → kategorisini bul → süreyi bul → tarihle karşılaştır.
3. Cevap izlediği yolla birlikte verilir: "Evet; elektronikte süre 14 gün, teslimden 10 gün geçmiş."

## Sık hatalar

- RAG'da aramanın doğru parçayı getirip getirmediğini ölçmemek.
- CAG'da "sığıyor" diye her şeyi yüklemek; uzun bağlamda ayrıntı gözden kaçabilir.
- KAG'ı basit soru-cevap için kurmak.

## Best practice

| Yap | Yapma |
|-----|-------|
| RAG ile basit bir taban kur ve ölç | Ölçmeden bilgi grafiği kurmak |
| Canlı veriyi araçla sorgula | Sipariş durumunu önbelleğe veya indekse koymak |
| Belge değişince indeks ve önbelleği yenile | Eski sürümü kullanılabilir bırakmak |

**Kontrol listesi**

- [ ] Gerçek sorulardan test listesi var
- [ ] Yetkisiz belge bağlama girmiyor
- [ ] Cevapta kaynak gösteriliyor

## Görseldeki sadeleştirmeler

- **RAG yalnızca vektör benzerliği değildir.** Anahtar kelime ve karma arama da kullanılır.
- **"Answer instantly" abartılı.** CAG arama adımını kaldırır, ama model yine cevap üretir ve önbellek büyüdükçe bellek ve maliyet artar.
- **"Every step can be explained" iddialı.** Grafik yolu gösterilebilir; grafik yanlış çıkarılmışsa cevap da yanlış olur.
- Üçü birbirini dışlamaz: sabit kurallar önbellekte, değişen kayıtlar aramayla gelebilir. Sipariş tarihi gibi canlı veri için araç çağrısı gerekir.

## Kendini dene

1. 20 sayfalık, yılda bir değişen bir el kitabı için hangisi? Neden?
2. Her gün yüzlerce yeni destek kaydı ekleniyorsa?
3. "Bu tedarikçinin geciktirdiği parçaları kullanan ürünler hangileri?" sorusu neden RAG'ı zorlar?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| RAG | 2020 | M | ✅ güncel |  |
| CAG | 2024 | M | ✅ güncel |  |
| KAG | 2024 | M | ✅ güncel |  |
| GraphRAG | 2024 | M | ✅ güncel |  |

**Bugün için best practice:** Önce RAG tabanı kur; küçük ve sabit veride sağlayıcının prompt caching özelliğini dene.

## Kaynaklar

CAG ve KAG'ın adları ve temel yaklaşımları arXiv özeti ve proje README'sinden kontrol edildi; karşılaştırma tablosu ve örnekler genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/your-llm-doesnt-know-your-data-here-are-share-7533958979958419456-jXZ_/)
- [Don't Do RAG: CAG makalesi](https://arxiv.org/abs/2412.15605)
- [KAG makalesi](https://arxiv.org/abs/2409.13731), [OpenSPG/KAG](https://github.com/OpenSPG/KAG)
- İlgili kayıtlar: [Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md), [Araç haritası](../2026-12-modern-ai-ecosystem-tools/README.md)
