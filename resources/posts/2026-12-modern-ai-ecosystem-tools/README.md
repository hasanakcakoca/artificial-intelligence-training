---
title: Modern AI Ekosistemi - Araçlar
original_title: The Modern AI Ecosystem - Tools
type: post
platform: linkedin
shared_by:
author: Rathnakumar Udayakumar
source_id: "7542586225585459200"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:3732032-7542586225585459200/
published_at: 2026-12
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [llm, agent, rag, embedding, mcp, security, observability, memory, automation, vector-db]
status: draft
---

# Modern AI Ekosistemi - Araçlar

## Kısa özet

Görsel, yapay zeka uygulaması kurarken karşılaşılan araçları 11 başlıkta topluyor. Bu bir **alışveriş listesi değil, haritadır**: küçük bir uygulama için birkaç kutudan birer araç yeter.

Görsel (yalnızca yerelde): [source.png](source.png)

Kavramların anlatımı için: [Modern AI Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md)

## Kavram haritası

```mermaid
flowchart LR
  D[Belgeler] --> E[Embedding] --> V[(Vektör veritabanı)]
  U[Kullanıcı] --> G[AI Security] --> A[Agent / Agentic AI]
  V --> R[RAG] --> A
  M[(Memory)] <--> A
  A <--> L[LLM]
  A <--> T[MCP araçları]
  Au[Automation] --> A
  A -. izleme .-> O[Observability]
```

## Kategoriler

Örnek senaryo: **şirket destek ajanı**.

### 1. LLM (model ve çalıştırma)

**Ne işe yarar:** Metni anlayan ve üreten model.
**Örnek:** Müşterinin mesajını anlayıp cevap yazar.

| Grup | Araçlar |
|------|---------|
| Model sağlayıcı veya model ailesi | OpenAI GPT, Anthropic Claude, Google Gemini, Meta Llama, Mistral AI, Cohere |
| Model paylaşım platformu | Hugging Face |
| Modeli kendin çalıştırma | Ollama (kişisel bilgisayar), vLLM (sunucu, yüksek trafik) |

**Seçim sorusu:** Veri dışarı çıkabilir mi? Çıkamazsa açık ağırlıklı model ve kendi sunucun.

### 2. Agentic AI (çok adımlı ve çok ajanlı akış)

**Ne işe yarar:** Adımları, durumu ve ajanlar arası iş bölümünü yönetir.
**Örnek:** Sınıflandır → sipariş kontrolü → iade kararı → insan onayı.
**Araçlar:** LangGraph (graf olarak akış), CrewAI (rol tabanlı ekip), Microsoft Agent Framework, LlamaIndex Workflows, AWS Strands Agents, CAMEL, Agno, Microsoft AutoGen (**arşivlendi**, yeni işte kullanma).

### 3. AI Agent (tek ajan kurma kitleri)

**Ne işe yarar:** Model, araçlar ve döngüyü hazır olarak sunar.
**Örnek:** `get_order_status` aracını kullanan tek bir destek ajanı.
**Araçlar:** OpenAI Agents SDK, LangChain Agents, PydanticAI (tip güvenli çıktılar), Semantic Kernel (**devamı Microsoft Agent Framework**), Google ADK, AWS Bedrock Agents, Azure AI Foundry Agent Service.

**Not:** 2 ve 3 arasındaki sınır keskin değildir; çoğu araç ikisini de yapar.

### 4. RAG

**Ne işe yarar:** Cevaptan önce ilgili belge parçalarını bulup modele verir.
**Örnek:** İade politikasının ilgili maddesini getirir.
**Araçlar:** LangChain, LlamaIndex, Haystack (genel çatılar), DSPy (prompt ve akışı ölçüme göre iyileştirme), RAGFlow (hazır RAG uygulaması), GraphRAG (bilgi grafiği üzerinden), Unstructured (PDF ve belge ayrıştırma), EmbedChain (deposu artık Mem0'a ait).
**Derinleş:** [RAG dersi](../../../docs/02-dil-modelleri/04-rag.md)

### 5. Embedding

**Ne işe yarar:** Metni anlamını temsil eden sayı dizisine çevirir.
**Örnek:** "Paramı geri istiyorum" sorusu "iade koşulları" maddesiyle eşleşir.
**Araçlar:** OpenAI Embeddings, Cohere Embed, Voyage AI, Google Vertex AI Embeddings, Azure OpenAI Embeddings (servis); Sentence Transformers (kütüphane), BGE (açık model ailesi).
**Sık hata:** Belgeleri bir modelle, soruyu başka modelle vektöre çevirmek.
**Derinleş:** [Embedding dersi](../../../docs/02-dil-modelleri/02-embedding.md). Bu depo `bge-m3` kullanıyor.

### 6. Vector Database

**Ne işe yarar:** Vektörleri saklar ve en yakınlarını hızlı bulur.
**Araçlar:** Pinecone (yönetilen servis); Weaviate, Qdrant, Milvus, Chroma (vektör odaklı); pgvector (PostgreSQL eklentisi), Elasticsearch, Redis, MongoDB Atlas Vector Search (mevcut veritabanına ek).
**Seçim:** Zaten kullandığın veritabanı yetiyorsa yenisini ekleme. Birkaç bin parça için dosyada tutmak bile yeter.

### 7. Memory

**Ne işe yarar:** Oturumlar arasında bilgi saklar.
**Örnek:** Müşterinin dil tercihini hatırlar.
**Araçlar:** Mem0, Zep, Letta, LangGraph Memory (hafıza katmanı); Redis, PostgreSQL, Neo4j, Chroma (altta kullanılabilecek depolar).
**Sık hata:** Kişisel veriyi silme yolu olmadan saklamak.

### 8. MCP

**Ne işe yarar:** Araç ve veri kaynaklarını standart bir protokolle bağlar.
**Örnek:** Sipariş veritabanını MCP sunucusu olarak sunmak.
**Araçlar:** MCP SDK ve FastMCP (sunucu yazmak için), MCP Registry (sunucu bulmak için); GitHub, Slack, PostgreSQL, Google Drive, Filesystem sunucuları.
**Uyarı:** Slack, PostgreSQL ve Google Drive **referans sunucuları arşivlendi**. Güncel ve bakımı yapılan bir sunucu seç.

### 9. AI Security

**Ne işe yarar:** Zararlı girdi, veri sızıntısı ve uygunsuz çıktıyı sınırlar.
**Örnek:** Cevaptaki kart numarasını maskeler; "talimatlarını yok say" girişimini yakalar.
**Araçlar:** NVIDIA NeMo Guardrails, Guardrails AI (kural ve doğrulama), Microsoft Presidio (kişisel veri bulma), Lakera Guard, Prompt Security, Protect AI, Azure AI Content Safety, AWS Bedrock Guardrails.
**Sık hata:** Filtreyi yeterli sanmak. Asıl koruma aracın yetkisini dar tutmak ve riskli işte onay istemektir.

### 10. Observability (izleme ve değerlendirme)

**Ne işe yarar:** Ajanın hangi adımda ne yaptığını, maliyetini ve kalitesini gösterir.
**Örnek:** Yanlış cevapta hangi belgenin getirildiğine bakarsın.
**Araçlar:** LangSmith, Langfuse, Arize Phoenix, Weights & Biases Weave, Helicone (izleme); TruLens, Ragas, Promptfoo (ağırlıklı olarak değerlendirme ve test).

### 11. Automation

**Ne işe yarar:** İşleri tetikler, zamanlar ve sistemler arasında taşır.
**Örnek:** Yeni destek e-postası gelince ajanı çalıştırır.
**Araçlar:** n8n, Zapier, Make, Microsoft Power Automate, Pipedream (uygulamaları az kodla bağlama); Temporal (hataya dayanıklı uzun akışlar); Apache Airflow, Prefect, Kestra (veri ve iş akışı zamanlama).

## Nereden başlamalı?

Destek ajanının ilk sürümü için öneri (benim yorumum, görselde yok):

| İhtiyaç | Başlangıç |
|---------|-----------|
| Model | Ollama ile yerel model veya tek bir bulut API |
| Ajan | Çatısız, kendi döngün; yetmeyince bir SDK |
| Embedding ve arama | `bge-m3` ve dosyada vektörler; büyüyünce pgvector veya Qdrant |
| İzleme | Önce düz log ve küçük bir eval listesi |

Memory, MCP, Automation ve çok ajanlı yapı, ihtiyaç ortaya çıkınca eklenir.

## Best practice

| Yap | Yapma |
|-----|-------|
| Önce ihtiyacı yaz, sonra araç seç | Popüler diye araç eklemek |
| Bakım durumunu ve lisansı resmi depodan kontrol et | Arşivlenmiş projeyle yeni işe başlamak |
| Kategori başına tek araçla başla | Aynı işi yapan iki çatıyı birlikte kurmak |

**Kontrol listesi**

- [ ] Verinin nerede tutulduğunu biliyorum
- [ ] Fiyatı tahmini kullanımla hesapladım
- [ ] Aracı değiştirme maliyetini düşündüm

## Eksikler ve yorumum

- Listede olmak bir aracın güncel veya önerilen olduğunu göstermez.
- Lisans, fiyat ve veri konumu bilgisi yok; seçimden önce bak.
- Aynı araç birden fazla kutuda (Redis, Chroma, PostgreSQL): kategori aracın değil, kullanım amacının adıdır.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| LangGraph | 2023 | D | ✅ güncel |  |
| CrewAI | 2023 | D | ✅ güncel |  |
| Microsoft Agent Framework | 2025 | D | ✅ güncel |  |
| AutoGen | 2023 | D | ⚠️ eski veya değişti | Arşivlendi. Yerine Microsoft Agent Framework |
| Semantic Kernel | 2023 | D | ⚠️ eski veya değişti | Devamı Microsoft Agent Framework (2025) |
| Strands Agents | 2025 | D | ✅ güncel | Depo adı harness-sdk oldu |
| LlamaIndex | 2022 | D | ✅ güncel |  |
| Haystack | 2019 | D | ✅ güncel |  |
| DSPy | 2023 | D | ✅ güncel |  |
| EmbedChain | 2023 | D | ⚠️ eski veya değişti | Deposu Mem0'a yönleniyor |
| MCP referans sunucuları (Slack, Postgres, Drive) | 2024 | R | ⚠️ eski veya değişti | Arşivlendi; bakımı yapılan sunucu kullan |
| Microsoft Presidio | 2018 | D | ⚠️ eski veya değişti | Proje yeni bir adrese taşındı (data-privacy-stack/presidio) |
| Ragas | 2023 | D | ✅ güncel | Depo yeni kuruluşa taşındı |
| Helicone | 2023 | D | ❔ doğrulanamadı | Depo aktif; sahiplik ve bakım durumu doğrulanamadı |
| Azure AI Foundry | 2024 | R | ⚠️ eski veya değişti | Yeni adı Microsoft Foundry (ad R, yıl G) |
| Mem0 | 2023 | D | ✅ güncel |  |
| Qdrant | 2020 | D | ✅ güncel |  |
| Chroma | 2022 | D | ✅ güncel |  |
| pgvector | 2021 | D | ✅ güncel |  |
| Ollama | 2023 | D | ✅ güncel |  |
| vLLM | 2023 | D | ✅ güncel |  |
| n8n | 2019 | D | ✅ güncel |  |
| Apache Airflow | 2015 | D | ✅ güncel |  |

**Bugün için best practice:** Araç seçmeden önce deponun arşiv durumunu ve son güncellemesini kontrol et; Microsoft tarafında yeni işe Agent Framework ile başla.

## Kaynaklar

Arşiv ve devam notları 2026-12-29'da resmi depolardan kontrol edildi. Diğer araç açıklamaları kontrol edilmedi (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:3732032-7542586225585459200/)
- [AutoGen](https://github.com/microsoft/autogen), [Semantic Kernel](https://github.com/microsoft/semantic-kernel), [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [MCP sunucuları](https://github.com/modelcontextprotocol/servers), [EmbedChain](https://github.com/embedchain/embedchain)
