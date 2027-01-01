# Güncellik ve doğrulama raporu

Kontrol tarihi: 2026-12-29. Kapsam: 20 kayıt. [Dizine dön](README.md)

Sonradan eklenen [Ücretsiz Yapay Zeka Kursları](posts/2026-03-free-ai-courses/README.md) kaydı 2026-12-30 tarihinde ayrıca kontrol edildi ve aşağıdaki sayımlara dahil değil. Bulgular: "hepsi ücretsiz" iddiası ve Meta "kurs" adresi hatalı; Anthropic ve NVIDIA adresleri değişmiş.

## Neyi kontrol ettim, neyi etmedim

- **Kontrol edilen:** yayın ve açılış yılları, arşiv durumu, sürüm destek tarihleri, ad değişiklikleri, görsellerdeki somut iddiaların bir kısmı.
- **Kontrol edilmeyen:** her kayıttaki her cümle ve her tanım. Bu yüzden bu tur `status` alanını değiştirmedi; `verified` yalnızca tanımları ayrıca karşılaştırılan kayıtlarda.
- Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

## Hatalı olanlar

| Konu | Yıl | Ne olmuş, ne kullanılmalı | Kayıtlar |
|---|---|---|---|
| Görselde prompt tuning 'prompt yazma' gibi sunulmuş | 2021 | Eğitim yöntemidir | [1](posts/2026-11-build-ai-agents-from-scratch/README.md) |
| Görselde FastAPI arayüz aracı gibi sunulmuş | - | FastAPI arka uç kütüphanesidir | [1](posts/2026-11-build-ai-agents-from-scratch/README.md) |
| Görseldeki N+1 örneği | - | Lazy loading kapalıysa N+1 değil, null hatası olur (denendi) | [1](posts/2026-10-ef-core-10-queries-to-stop-writing/README.md) |
| Görseldeki 'hybrid' kodu | - | İki yoldan birini seçiyor; hibrit ikisini birleştirir | [1](posts/2026-07-sql-like-to-semantic-search/README.md) |
| Görseldeki '%0,1 getirme maliyeti, 2025' iddiası | 2024 | %0,1 indeksleme maliyeti; yazı Kasım 2024 | [1](posts/2026-05-classic-vs-graph-vs-agentic-rag/README.md) |

## Eski veya değişmiş olanlar

| Konu | Yıl | Ne olmuş, ne kullanılmalı | Kayıtlar |
|---|---|---|---|
| ReAct | 2022 | Fikir geçerli; elle prompt yerine modelin tool calling özelliğini kullan (G) | [1](posts/2026-12-modern-ai-agent-stack/README.md) [2](posts/2026-10-ai-agent-vs-workflow/README.md) [3](posts/2026-11-build-ai-agents-from-scratch/README.md) |
| AutoGen | 2023 | Arşivlendi. Yerine Microsoft Agent Framework | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) [2](posts/2026-10-ai-agent-vs-workflow/README.md) |
| Semantic Kernel | 2023 | Devamı Microsoft Agent Framework (2025) | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) |
| EmbedChain | 2023 | Deposu Mem0'a yönleniyor | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) |
| MCP referans sunucuları (Slack, Postgres, Drive) | 2024 | Arşivlendi; bakımı yapılan sunucu kullan | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) [2](posts/2026-11-mcp-vs-api/README.md) |
| Microsoft Presidio | 2018 | Proje yeni bir adrese taşındı (data-privacy-stack/presidio) | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) |
| Azure AI Foundry | 2024 | Yeni adı Microsoft Foundry (ad R, yıl G) | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) [2](posts/2026-10-production-ready-ai-agents-dotnet/README.md) [3](posts/2026-06-dotnet-ai-roadmap/README.md) |
| MCP Python SDK 1.x (`FastMCP`) | 2024 | SDK 2.x'te `MCPServer` | [1](posts/2026-11-mcp-vs-api/README.md) |
| `nginx:1.27` etiketi (örnek manifest) | 2024 | Güncel kararlı etiketi Docker Hub'dan seç | [1](posts/2026-10-docker-vs-kubernetes/README.md) |
| Chain-of-Thought | 2022 | Akıl yürütme modellerinde elle kurmak çoğu zaman gereksiz (G) | [1](posts/2026-11-build-ai-agents-from-scratch/README.md) |
| Örnek model adları (GPT-4/5, Claude 3, Gemini 1.5, Llama 3) | 2023-2025 | Sağlayıcının güncel model listesine bak | [1](posts/2026-10-ai-ml-dl-genai-llm-rag-agentic/README.md) |
| DALL-E | 2021 | OpenAI görsel üretimde GPT Image modellerine geçti | [1](posts/2026-10-ai-ml-dl-genai-llm-rag-agentic/README.md) |
| MediatR | 2014 | Lisans anahtarı isteyen ticari modele geçti; düz handler sınıfı yeterli olabilir | [1](posts/2026-06-developer-to-ai-architect/README.md) [2](posts/2026-06-dotnet-ai-roadmap/README.md) |
| .NET 9 | 2024 | Desteği 10 Kasım 2026'da bitti. .NET 10 LTS veya .NET 11 kullan | [1](posts/2026-07-sql-like-to-semantic-search/README.md) |

## Doğrulanamayanlar

| Konu | Yıl | Ne olmuş, ne kullanılmalı | Kayıtlar |
|---|---|---|---|
| Helicone | 2023 | Depo aktif; sahiplik ve bakım durumu doğrulanamadı | [1](posts/2026-12-modern-ai-ecosystem-tools/README.md) |
| SOAR | bilinmiyor | Terimin yılı için kaynak doğrulanamadı | [1](posts/2026-11-siem-vs-soar-vs-xdr/README.md) |
| JEV (Judge, Execute, Verify) | - | Yerleşik bir standart olarak bulunamadı | [1](posts/2026-10-production-ready-ai-agents-dotnet/README.md) |
| Görseldeki 'kullanımların %70'i' iddiası | - | Kaynak gösterilmemiş | [1](posts/2026-05-classic-vs-graph-vs-agentic-rag/README.md) |

## Yıllara göre teknoloji haritası

| Yıl | Teknoloji veya yaklaşım |
|---|---|
| 2005 | SIEM |
| 2013 | Docker |
| 2014 | Kubernetes, MediatR |
| 2015 | Apache Airflow |
| 2017 | Transformer |
| 2018 | XDR, Microsoft Presidio |
| 2019 | Haystack, n8n |
| 2020 | Diffusion modelleri (DDPM), RAG, Qdrant |
| 2021 | LoRA (fine-tuning), Prefix ve prompt tuning, pgvector, DALL-E |
| 2022 | Chain-of-Thought, ReAct, LangChain, LlamaIndex, Chroma |
| 2023 | Semantic Kernel, AutoGen, EmbedChain, Ragas, Helicone, LangGraph, CrewAI, DSPy, Mem0, Ollama, vLLM, AutoGPT |
| 2023-2025 | Örnek model adları (GPT-4/5, Claude 3, Gemini 1.5, Llama 3) |
| 2024 | GraphRAG, CAG, KAG, LazyGraphRAG, MCP, .NET 9, Azure AI Foundry, OpenAI Swarm, MCP referans sunucuları (Slack, Postgres, Drive), MCP Python SDK 1.x (`FastMCP`), PydanticAI, `nginx:1.27` etiketi (örnek manifest) |
| 2025 | A2A, Agent Skills, AG-UI, .NET 10 (LTS), EF Core 10, Microsoft Agent Framework, Strands Agents, OpenAI Agents SDK, Google ADK |
| 2026 | OWASP LLM Top 10 |

## Kayıt bazında

| Kayıt | Eski | Hatalı | Belirsiz |
|---|---|---|---|
| [Modern AI Ajan Yığını](posts/2026-12-modern-ai-agent-stack/README.md) | 1 | 0 | 0 |
| [Modern AI Ekosistemi - Araçlar](posts/2026-12-modern-ai-ecosystem-tools/README.md) | 6 | 0 | 1 |
| [Agentic AI'ı Anlamak - İç İçe Halkalar](posts/2026-11-understand-agentic-ai/README.md) | 0 | 0 | 0 |
| [RAG, CAG ve KAG Karşılaştırması](posts/2026-12-rag-vs-cag-vs-kag/README.md) | 0 | 0 | 0 |
| [MCP ve API Farkı](posts/2026-11-mcp-vs-api/README.md) | 2 | 0 | 0 |
| [SIEM, SOAR ve XDR Karşılaştırması](posts/2026-11-siem-vs-soar-vs-xdr/README.md) | 0 | 0 | 1 |
| [AI Ajanı ve AI İş Akışı Farkı](posts/2026-10-ai-agent-vs-workflow/README.md) | 2 | 0 | 0 |
| [Docker ve Kubernetes Farkı](posts/2026-10-docker-vs-kubernetes/README.md) | 1 | 0 | 0 |
| [Sıfırdan AI Ajanı Kurmak - 10 Adım](posts/2026-11-build-ai-agents-from-scratch/README.md) | 2 | 2 | 0 |
| [Üretime Hazır AI Ajanları (.NET, React, RAG, MCP, Azure) Yol Haritası](posts/2026-10-production-ready-ai-agents-dotnet/README.md) | 1 | 0 | 1 |
| [.NET Geliştiricisinden AI/ML Mühendisine Yol Haritası](posts/2026-10-dotnet-developer-to-ai-engineer/README.md) | 0 | 0 | 0 |
| [.NET Geliştiricisine AI İçin Ne Kadar Python Gerekir?](posts/2026-10-how-much-python-for-dotnet-developers/README.md) | 0 | 0 | 0 |
| [C# Geliştiricisinden AI Mühendisine - Uygulama Mimarisi](posts/2026-10-csharp-developer-to-ai-engineer-architecture/README.md) | 0 | 0 | 0 |
| [AI, ML, DL, GenAI, LLM, RAG ve Agentic AI Farkı](posts/2026-10-ai-ml-dl-genai-llm-rag-agentic/README.md) | 2 | 0 | 0 |
| [EF Core 10'da Yazmayı Bırakman Gereken 7 Sorgu](posts/2026-10-ef-core-10-queries-to-stop-writing/README.md) | 0 | 1 | 0 |
| [Geliştiriciden AI Mimarına Yol Haritası](posts/2026-06-developer-to-ai-architect/README.md) | 1 | 0 | 0 |
| [SQL LIKE'tan Anlamsal Aramaya](posts/2026-07-sql-like-to-semantic-search/README.md) | 1 | 1 | 0 |
| [.NET Geliştiricisinden AI Mühendisine: Eski Yol, Yeni Yol](posts/2026-06-dotnet-to-ai-engineer-data-bridge/README.md) | 0 | 0 | 0 |
| [Klasik RAG, Graph RAG ve Agentic RAG](posts/2026-05-classic-vs-graph-vs-agentic-rag/README.md) | 0 | 1 | 1 |
| [.NET + AI Yol Haritası - CRUD API'den AI Mimarına](posts/2026-06-dotnet-ai-roadmap/README.md) | 2 | 0 | 0 |

## Best practice: arşivi güncel tutmak

1. **Yayın tarihi ile kontrol tarihini ayrı tut** (`published_at`, `checked_at`).
2. **Durumu dayanağıyla yaz.** Kaynaksız "güncel" deme.
3. **Eskiyi silme, işaretle** ve yerine ne kullanıldığını yaz.
4. **Sürüme bağlı konuları 6 ayda bir**, kavram anlatımlarını yılda bir gözden geçir.
5. **Her kasımda .NET sürümü ve destek tarihlerini** kontrol et.
6. **Araç listelerinde arşiv durumuna bak;** depo aktif görünse de sahiplik veya lisans değişmiş olabilir.
7. **Kod örneklerini yeniden çalıştır;** çalışan örnek en güçlü doğrulamadır.
