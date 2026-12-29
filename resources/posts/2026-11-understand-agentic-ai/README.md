---
title: Agentic AI'ı Anlamak - İç İçe Halkalar
original_title: Understand Agentic AI
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7531633750913519616"
source_url: https://www.linkedin.com/posts/from-ai-ml-to-agentic-ai-each-ring-share-7531633750913519616-AgbA/
published_at: 2026-11
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [ai, ml, deep-learning, gen-ai, agent, agentic-ai]
status: draft
---

# Agentic AI'ı Anlamak - İç İçe Halkalar

## Kısa özet

Görsel, yapay zekadaki terimleri içten dışa beş halka olarak gösteriyor: her halka bir öncekinin üzerine yeni yetenek ekliyor. "Agentic AI" sıfırdan gelen bir şey değil; altında makine öğrenmesi, derin öğrenme ve üretken modeller var.

Görsel (yalnızca yerelde): [source.png](source.png)

## Halkalar

```mermaid
flowchart LR
  A[AI ve ML<br/>örüntü bulur] --> B[Deep Learning<br/>çok katmanlı ağ] --> C[Gen AI<br/>içerik üretir] --> D[AI Agent<br/>görevi bitirir] --> E[Agentic AI<br/>süreci yürütür]
```

Örnek senaryo: **e-ticarette iade**. Her halkada aynı iş biraz daha ileri gider.

| Halka | İade örneğinde ne yapar? |
|-------|--------------------------|
| AI ve ML | Siparişin iade edilme olasılığını tahmin eder |
| Deep Learning | Müşterinin gönderdiği fotoğraftan hasarı tanır |
| Gen AI | Müşteriye açıklayıcı bir cevap yazar |
| AI Agent | Siparişi sorgular ve iade kaydını açar |
| Agentic AI | Birkaç ajanla iade, kargo ve ödeme sürecini insan onayıyla yürütür |

## 1. AI ve ML: veriden örüntü bulur

| Kavram | Anlamı | Örnek |
|--------|--------|-------|
| Supervised learning | Doğru cevabı belli örneklerden öğrenme | Etiketli e-postalardan spam tanıma |
| Unsupervised learning | Etiketsiz veride grup veya yapı bulma | Müşterileri davranışa göre kümeleme |
| Reinforcement learning | Deneme ve ödülle öğrenme | Oyun oynayan ajan |
| Classification | Sınıf tahmini | "İade eder / etmez" |
| Regression | Sayı tahmini | Gelecek ayın satışı |

**Derinleş:** [Yapay zeka nedir](../../../docs/01-temeller/01-yapay-zeka-nedir.md), [iade riski örneği](../../../workspaces/examples/001-iade-riski/README.md), [satış tahmini](../../../projects/sayisal-tahmin/README.md)

## 2. Deep Learning: çok katmanlı sinir ağları

| Kavram | Anlamı | Örnek |
|--------|--------|-------|
| Neural networks | Ağırlıkları eğitimle ayarlanan katmanlar | El yazısı rakam tanıma |
| CNN | Görüntüde yerel desenleri yakalayan ağ | Hasarlı ürün fotoğrafı |
| RNN ve LSTM | Diziyi sırayla işleyen ağlar | Zaman serisi |
| Attention | Girdinin hangi kısmına bakılacağını ağırlıklandırma | "O" zamirinin neye işaret ettiği |
| Transformer | Attention temelli mimari; bugünkü dil modellerinin çoğu | Çeviri, sohbet |

**Derinleş:** [Nöron ve sinir ağı](../../../docs/01-temeller/02-noron-ve-sinir-agi.md), [Attention ve Transformer](../../../docs/02-dil-modelleri/03-attention-ve-transformer.md), [görüntü tanıma](../../../projects/goruntu-tanima/README.md)

## 3. Gen AI: metin, kod, görüntü, ses üretir

| Kavram | Anlamı | Örnek |
|--------|--------|-------|
| LLM | Büyük dil modeli | Soru cevaplama |
| Diffusion | Gürültüden adım adım görüntü üretme | Ürün görseli |
| Multimodal | Birden fazla veri türünü işleme | Fatura fotoğrafını okuma |
| Prompt engineering | Talimatı ve örnekleri iyi kurma | "Yalnızca şu JSON ile cevap ver" |
| RAG | Cevaptan önce ilgili belgeyi getirme | İade politikasından madde bulma |
| Fine-tuning | Modeli kendi örneklerinle ek eğitme | Şirket üslubunda cevap |

**Sık hata:** Yeni bilgi öğretmek için önce fine-tuning'e başvurmak. Değişen bilgi için genellikle RAG daha uygundur.
**Derinleş:** [RAG](../../../docs/02-dil-modelleri/04-rag.md), [Fine-tuning](../../../docs/02-dil-modelleri/05-fine-tuning.md)

## 4. AI Agent: plan yapar, araç kullanır, görevi bitirir

| Kavram | Anlamı | Örnek |
|--------|--------|-------|
| Tool calling | Model fonksiyon çağrısı ister, uygulama çalıştırır | `get_order_status` |
| Planning ve reasoning | Adımları belirleme | Önce siparişi bul, sonra süreyi kontrol et |
| Short-term memory | Süren görevin bağlamı | Az önce bulunan sipariş numarası |
| MCP | Araçları bağlayan açık standart | Sipariş sistemi sunucusu |
| Computer use | Ekranı görüp fare ve klavye kullanma | API'si olmayan eski panel |
| Self-correction | Hatayı görüp yeniden deneme | Geçersiz çağrıyı düzeltme |

**Derinleş:** [Modern AI Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md)

## 5. Agentic AI: ajan ekipleri tüm süreci yürütür

| Kavram | Anlamı | Örnek |
|--------|--------|-------|
| Multi-agent orchestration | Ajanlar arası iş bölümü ve sıra | İade, kargo ve ödeme ajanları |
| Long-term memory | Oturumlar arası saklanan bilgi | Müşterinin tercihi |
| Guardrails | Girdi, çıktı ve eylem sınırları | Tutar sınırı |
| Human in the loop | Riskli adımda insan onayı | Yüksek tutarlı iade |
| A2A (Agent-to-Agent) | Farklı ajanların haberleşmesi için protokol | Başka firmanın kargo ajanı |
| Evals ve observability | Kaliteyi ölçme, adımları izleme | Senaryo testleri ve loglar |
| Recovery ve rollback | Hatada devam etme veya geri alma | Ödeme başarısızsa iade kaydını iptal |

**MCP ile A2A farkı:** MCP ajanı **araçlara ve veriye**, A2A ajanı **başka ajanlara** bağlar.

**Derinleş:** [Araç haritası](../2026-12-modern-ai-ecosystem-tools/README.md)

## Best practice

| Yap | Yapma |
|-----|-------|
| İşi çözen en iç halkada kal | Basit tahmin için ajan ekibi kurmak |
| Güvenlik ve eval'i her halkada uygula | Bunları en dış halkaya bırakmak |
| Hata durumunda geri alma yolunu tasarla | Yalnız başarılı senaryoyu düşünmek |

**Kontrol listesi**

- [ ] Hangi halkaya ihtiyacım olduğunu gerekçelendirdim
- [ ] İnsana devir koşulu tanımlı
- [ ] Adımlar izlenebiliyor

## Eksikler ve yorumum

- Halkalar öğretici bir sadeleştirmedir, kesin bir alt küme ilişkisi değil. Örneğin bütün AI, makine öğrenmesi değildir (kural tabanlı sistemler de AI sayılır).
- Guardrails, insan onayı ve eval en dış halkada duruyor; tek ajanlı basit bir sistemde de gerekir.
- "AI Agent" ile "Agentic AI" ayrımı kaynaktan kaynağa değişir.
- Her iş dış halkayı gerektirmez. En içteki yeterli çözümü seç: tahmin için ML, sabit akış için düz kod.

## Kendini dene

1. İade olasılığı tahmini hangi halkaya girer, neden LLM gerekmez?
2. Short-term ve long-term memory farkı nedir?
3. Rollback gerektiren bir adım örneği ver.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| Transformer | 2017 | M | ✅ güncel |  |
| Diffusion modelleri (DDPM) | 2020 | M | ✅ güncel |  |
| RAG | 2020 | M | ✅ güncel |  |
| LoRA (fine-tuning) | 2021 | M | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| A2A | 2025 | R | ✅ güncel |  |

**Bugün için best practice:** Halkaların eskisi geçersiz olmadı; ML ve kural tabanlı çözümler uygun işte hâlâ doğru tercih.

## Kaynaklar

Açıklamalar genel bilgiye dayanır, resmi belgelerle henüz karşılaştırılmadı (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/from-ai-ml-to-agentic-ai-each-ring-share-7531633750913519616-AgbA/)
