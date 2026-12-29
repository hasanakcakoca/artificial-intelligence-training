---
title: .NET + AI Yol Haritası - CRUD API'den AI Mimarına
original_title: .NET + AI Roadmap - From CRUD APIs to AI Architect
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7468156477149458432"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7468156477149458432/
published_at: 2026-06
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, roadmap, architecture, rag, agent, mlops, best-practices]
status: draft
---

# .NET + AI Yol Haritası

Görsel (yalnızca yerelde): [source.png](source.png)

## Doküman seti

| # | Doküman | Örnek |
|---|---------|-------|
| 1 | [Temel](01-temel.md) | [01_api.cs](examples/01_api.cs) |
| 2 | [Mimari](02-mimari.md) | [02_cqrs.cs](examples/02_cqrs.cs) |
| 3 | [AI temelleri](03-ai-temelleri.md) | [03_tokens_similarity.py](examples/03_tokens_similarity.py) |
| 4 | [RAG sistemleri](04-rag.md) | [04_rag_eval.py](examples/04_rag_eval.py) |
| 5 | [AI ajanları](05-ajanlar.md) | [05_agent.cs](examples/05_agent.cs) |
| 6 | [Üretimde AI](06-uretim.md) | [06_resilience.cs](examples/06_resilience.cs) |
| 7 | [MLOps](07-mlops.md) | [07_mlops.py](examples/07_mlops.py) |
| - | [**Best practice**](best-practices.md) | Kontrol listeleri |

Ortak senaryo: **e-ticaret destek sistemi** (sipariş, iade, kargo).

## Görselin analizi

### Yapısı

Merkezde hedef rol (**AI Solutions Architect**), çevresinde yedi yetkinlik alanı; altta zihniyet, ilerleme yolu, kaynak önerileri ve yazar tanıtımı.

```mermaid
flowchart LR
  F[1 Temel] --> M[2 Mimari] --> H((AI Çözüm Mimarı))
  A[3 AI temeli] --> R[4 RAG] --> H
  A --> G[5 Ajanlar] --> H
  P[6 Üretim AI] --> H
  O[7 MLOps] <--> H
```

Görselde oklar hepsini merkeze bağlar; yukarıdaki öncelik sırası benim yorumum.

### Güçlü yanları

- AI'ı sağlam arka uç bilgisinin **üzerine** koyuyor.
- RAG'ı yalnızca "arama" değil, kalite, üst veri, yeniden sıralama ve güvenlik olarak ele alıyor.
- Üretim başlığında maliyet, geri bildirim ve yedek plan var.

### Eksik veya tartışmalı yanları

| Konu | Yorum |
|------|-------|
| Prompt injection | Adıyla geçmiyor; RAG ve ajan için temel risktir |
| Yetkilendirme | Temelde var, ama RAG ve ajan araçlarında ayrıca gerekir |
| Eval'in yeri | 4 ve 6'da var; en baştan başlamalı |
| CQRS, MediatR, mikroservis | Zorunlu değil, ihtiyaca bağlı seçenek |
| MLOps | Hazır LLM kullanıyorsan feature store ve model eğitimi çoğu zaman gerekmez |
| Süre ve öncelik | Hangi maddenin ne kadar derin öğrenileceği belirtilmemiş |

## Öncelik önerisi

| Düzey | Konular |
|-------|---------|
| **Şart** | C#, ASP.NET Core, SQL, kimlik ve yetki, LLM temeli, tool calling, RAG, eval, güvenlik |
| **İşe göre** | Redis, Clean Architecture, DDD, hibrit arama, re-ranking, MCP, Docker |
| **İhtiyaç çıkınca** | CQRS, mikroservis, olay güdümlü yapı, Kubernetes, çok ajan, fine-tuning, feature store |

## İlerleme yolu: Learn, Build, Ship, Scale, Impact

| Aşama | Bitti sayılması için |
|-------|----------------------|
| Learn | Kavramı kendi cümlenle anlatıyorsun |
| Build | Çalışan bir örneğin ve testin var |
| Ship | Gerçek bir kullanıcı kullanıyor |
| Scale | Yük, maliyet ve güvenlik ölçülüyor |
| Impact | İş sonucu ölçülüyor (örneğin çözülen talep oranı) |

**Zihniyet:** meraklı kal, açıkta üret (gizli veri paylaşmadan), gerçek problem çöz, etkiye odaklan.

## Görseldeki kaynak önerileri

| Kaynak | Ne için |
|--------|---------|
| [Microsoft Learn](https://learn.microsoft.com), [.NET belgeleri](https://learn.microsoft.com/dotnet) | C#, ASP.NET Core, Azure |
| [Hugging Face](https://huggingface.co) | Açık modeller, veri setleri |
| [LangChain](https://www.langchain.com) | Python tarafında ajan ve RAG kütüphanesi |
| Pinecone, Weaviate | Vektör veritabanı |
| FastAPI | Python modelini servis etmek |
| Azure AI Services, OpenAI, Llama, Mistral | Model ve AI servisleri |

## Doğrulama durumu

Örnekler 2026-12-29'da çalıştırıldı. Açıklamalar genel bilgiye dayanır, resmi belgelerle tek tek karşılaştırılmadı (`status: draft`).

[Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7468156477149458432/)

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| MediatR | 2014 | D | ⚠️ eski veya değişti | Lisans anahtarı isteyen ticari modele geçti; düz handler sınıfı yeterli olabilir |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| A2A | 2025 | R | ✅ güncel |  |
| OWASP LLM Top 10 | 2026 | R | ✅ güncel | 2026 listesi yayımda; 2025 ve öncesiyle yetinme |
| Azure AI Foundry | 2024 | R | ⚠️ eski veya değişti | Yeni adı Microsoft Foundry (ad R, yıl G) |
| RAG | 2020 | M | ✅ güncel |  |

**Bugün için best practice:** MediatR isteğe bağlı; güvenlikte OWASP'ın 2026 listesine bak; .NET 10 LTS veya 11.

