---
title: AI, ML, DL, GenAI, LLM, RAG ve Agentic AI Farkı
original_title: Difference Between AI, ML, DL, GenAI, LLMs, RAG & Agentic AI
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7512097824579289088"
source_url: https://www.linkedin.com/posts/ai-ml-llm-rag-genai-dl-agentic-share-7512097824579289088-Ue9e/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [ai, ml, deep-learning, gen-ai, llm, rag, agentic-ai, glossary]
status: draft
---

# AI, ML, DL, GenAI, LLM, RAG, Agentic AI

## Kısa özet

Terimler ilişkilidir ama birbirinin yerine kullanılamaz. Dikkat: hepsi aynı türden değildir. **Bazıları alan adı, biri model türü, ikisi de o modeli kullanma biçimidir.**

Görsel (yalnızca yerelde): [source.png](source.png)

Halkaların ayrıntısı: [Agentic AI'ı anlamak](../2026-11-understand-agentic-ai/README.md)

## Doğru resim

```mermaid
flowchart TB
  subgraph AI[AI: akıllı davranış]
    subgraph ML[ML: veriden öğrenme]
      subgraph DL[DL: çok katmanlı ağlar]
        subgraph GEN[GenAI: içerik üretme]
          LLM[LLM: dil modeli]
        end
      end
    end
  end
  LLM --> RAG[RAG: dış bilgiyle cevaplama]
  LLM --> AG[Agentic AI: hedefe yönelik eylem]
  RAG -. ajanın araçlarından biri olabilir .-> AG
```

| Terim | Türü | Tek cümle | Örnek |
|-------|------|-----------|-------|
| AI | Alan | Akıllı görünen davranış | Kural tabanlı uzman sistem |
| ML | AI'ın alt alanı | Kuralı veriden öğrenir | Spam filtresi |
| DL | ML'in alt alanı | Çok katmanlı sinir ağı kullanır | Görüntü tanıma |
| GenAI | Yetenek | Yeni içerik üretir | Görsel, müzik, metin |
| LLM | Model türü | Dili işler ve üretir | Claude, GPT, Llama, Qwen |
| RAG | Kullanım tekniği | Cevaptan önce bilgi getirir | Doküman sorgulama |
| Agentic AI | Sistem tasarımı | Plan yapar, araç kullanır, eylem yapar | İade işlemini yürüten ajan |

## Hangisine ihtiyacım var?

| İhtiyaç | Yaklaşım |
|---------|----------|
| Kural net ve sabit ("14 günü geçtiyse reddet") | Düz kod |
| Geçmiş veriden tahmin ("iade eder mi?") | ML |
| Görüntü veya sesten anlam | DL |
| Metin yazma veya özetleme | LLM |
| Şirket belgelerinden cevap | LLM ve RAG |
| Sistemlerde adım adım işlem yapma | Ajan |

**Kural:** Listede yukarıdaki yeterliyse aşağı inme.

## Depoda her terimin karşılığı

| Terim | Çalıştır veya oku |
|-------|-------------------|
| AI, ML, DL | [Yapay zeka nedir](../../../docs/01-temeller/01-yapay-zeka-nedir.md) |
| ML | [Metin sınıflandırma](../../../projects/metin-siniflandirma/README.md) |
| DL | [Görüntü tanıma](../../../projects/goruntu-tanima/README.md) |
| LLM | [Mini GPT](../../../labs/04-mini-gpt/README.md) |
| RAG | [Doküman sohbet](../../../projects/dokuman-sohbet/README.md) |
| Agentic AI | [C# tool calling örneği](../2026-10-csharp-developer-to-ai-engineer-architecture/README.md) |

## Best practice

| Yap | Yapma |
|-----|-------|
| Problemi yaz, sonra terimi seç | 'AI ekleyelim' diye başlamak |
| Kural yeterliyse kod yaz | Her karar için LLM çağırmak |
| Ekipte terimleri aynı anlamda kullan | Her model çağrısına ajan demek |

**Kontrol listesi**

- [ ] Basit çözümün neden yetmediğini yazdım
- [ ] Başarı ölçütü belli
- [ ] Yanlış cevabın bedelini biliyorum

## Görselle ilgili notlar

- **"Evrim" oku yanıltıcı.** RAG, LLM'den sonraki bir model nesli değildir; agentic AI de RAG'ın devamı değildir.
- **RAG doğruluk garantisi vermez.** Getirilen bilgi yanlış veya eskiyse cevap da öyle olur.
- **Model adları eskimiş** (Claude 3, Gemini 1.5 gibi). Kavramlar kalır, sürümler değişir.

## Kendini dene

1. Satranç oynayan kural tabanlı program ML midir?
2. "Fatura fotoğrafındaki tutarı oku" hangi satıra girer?
3. RAG kullanan her sistem ajan mıdır?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| Transformer | 2017 | M | ✅ güncel |  |
| Diffusion modelleri (DDPM) | 2020 | M | ✅ güncel |  |
| RAG | 2020 | M | ✅ güncel |  |
| Örnek model adları (GPT-4/5, Claude 3, Gemini 1.5, Llama 3) | 2023-2025 | G | ⚠️ eski veya değişti | Sağlayıcının güncel model listesine bak |
| DALL-E | 2021 | G | ⚠️ eski veya değişti | OpenAI görsel üretimde GPT Image modellerine geçti |
| AutoGPT | 2023 | D | ✅ güncel | Depo aktif; 2023'teki otonom döngü yaklaşımı yerine sınırlı ajan tercih edilir (G) |

**Bugün için best practice:** Model adı yerine kavramı öğren; model seçimini güncel listeden yap.

## Kaynaklar

Açıklamalar genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/ai-ml-llm-rag-genai-dl-agentic-share-7512097824579289088-Ue9e/)
