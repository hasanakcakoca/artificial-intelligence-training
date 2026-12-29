---
title: Modern AI Ajan Yığını
original_title: The Modern AI Agent Stack You Must Know in 2026
type: post
platform: linkedin
shared_by: aiforleaders
author: Brij Kishore Pandey
source_id: "7537992243668983808"
source_url: https://www.linkedin.com/posts/the-modern-ai-agent-stack-you-must-know-in-share-7537992243668983808-Tt1m/
published_at: 2026-12
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [agent, rag, mcp, eval]
status: draft
---

# Modern AI Ajan Yığını

## Kısa özet

Bir dil modeli tek başına yalnızca metin üretir. Onu iş yapan bir **ajana** dönüştüren, çevresine eklenen parçalardır: bilgi, hafıza, araçlar, kurallar, yardımcılar ve ölçüm. Paylaşımdaki görsel bu parçaları 12 kavramla anlatıyor. Aşağıda aynı kavramlar 5 katmana ayrıldı.

Görsel (yalnızca yerelde): [source.png](source.png)

> `published_at` gönderi ID'sinden tahmin edildi; sayfadan doğrulanmadı.

## Kavram haritası

```mermaid
flowchart TB
  subgraph K[1. Bilgi]
    RAG --> Context
    Memory --> Context
  end
  subgraph D[2. Davranış]
    Agent --> Agentic[Agentic AI]
  end
  subgraph Y[3. Yetenek]
    Tools
    MCP
    Skills
    Hooks
  end
  subgraph O[4. Ölçek]
    Orchestration --> Subagents
  end
  subgraph Q[5. Kalite]
    Eval
  end
  K --> D
  Y --> D
  D --> O
  O --> Q
  Q -. geri bildirim .-> D
```

## Ortak senaryo

Örnekler tek bir işi anlatır: **şirket destek ajanı**. Müşteri "Siparişim nerede, iade edebilir miyim?" diye yazıyor.

## 1. Bilgi

### RAG (Retrieval-Augmented Generation)

**Tek cümle:** Model cevap vermeden önce ilgili bilgiyi dış bir kaynaktan bulup önüne koyma yöntemi.
**Benzetme:** Kütüphaneciden doğru kitabı isteyip ona bakarak cevap vermek.
**Örnek:** Ajan iade politikası belgesinden ilgili paragrafı bulur ve cevabı ona dayandırır.
**Ne zaman kullanılır:** Bilgi modelin eğitiminde yoksa veya sık değişiyorsa.
**Sık hata:** Yanlış paragraf getirildiğinde modelin bunu fark edeceğini varsaymak.
**Derinleş:** [RAG dersi](../../../docs/02-dil-modelleri/04-rag.md), [doküman sohbet projesi](../../../projects/dokuman-sohbet/README.md)

### Context (Bağlam)

**Tek cümle:** Modelin o anda görebildiği her şey.
**Benzetme:** Çalışma masasının üstü. Masada olmayan kâğıdı okuyamazsın.
**Örnek:** Sistem talimatı, müşterinin mesajı, bulunan iade paragrafı ve sipariş kaydı.
**Ne zaman önemlidir:** Her zaman. Alan sınırlıdır ve [token](../../../docs/02-dil-modelleri/01-token.md) ile ölçülür.
**Sık hata:** "Ne kadar çok bilgi, o kadar iyi" sanmak. Gereksiz metin dikkati dağıtır.

### Memory (Hafıza)

**Tek cümle:** Turlar ve oturumlar arasında saklanan, gerektiğinde bağlama geri konan bilgi.
**Benzetme:** Not defteri.
**Örnek:** "Bu müşteri Türkçe yazışmayı tercih ediyor" notu haftaya da kullanılır.
**Ne zaman kullanılır:** Aynı şeyin tekrar tekrar sorulmaması gerektiğinde.
**Sık hata:** Eskiyen veya kişisel bilgiyi denetlemeden biriktirmek.

## 2. Davranış

### Agent (Ajan)

**Tek cümle:** Yalnızca cevap vermeyen, araç kullanarak eylem yapan model.
**Benzetme:** Yol tarif eden biri ile seni oraya götüren şoför arasındaki fark.
**Örnek:** "İade şöyle yapılır" demek yerine iade kaydını açar.
**Ne zaman kullanılır:** Adımlar önceden tam bilinmiyorsa. Sabit adımlı iş için düz bir program daha güvenilirdir.
**Sık hata:** Her işe ajan kurmak.

Temel döngü:

```python
while True:
    reply = model(messages, tools)
    messages.append(reply)
    if not reply.tool_calls:      # araç istemiyorsa iş bitti
        break
    for call in reply.tool_calls:
        messages.append(run_tool(call))
```

Bu kod yapıyı gösteren sözde koddur, doğrudan çalışmaz.

### Agentic AI

**Tek cümle:** Plan yapan, karar veren ve hatasını düzelten sistem yaklaşımı.
**Benzetme:** Satranç oyuncusu: birkaç hamle sonrasını düşünür, rakibe göre planını değiştirir.
**Örnek:** Kargo servisi yanıt vermezse ajan ikinci kaynaktan bakar, o da olmazsa insana devreder.
**Ne zaman kullanılır:** Çok adımlı ve sonucu belirsiz işlerde.
**Sık hata:** Durma koşulu koymamak (adım, süre ve maliyet sınırı).

## 3. Yetenek

### Tools (Araçlar)

**Tek cümle:** Ajanın çağırabildiği dış fonksiyonlar.
**Benzetme:** Alet çantası.
**Örnek:** Model aracın çağrılmasını ister, kodu uygulaman çalıştırır:

```json
{ "name": "get_order_status", "arguments": { "order_id": "A-1042" } }
```

**Ne zaman kullanılır:** Güncel veri okumak veya bir şeyi değiştirmek gerektiğinde.
**Sık hata:** Geri alınamaz işlemleri (para iadesi, silme) onaysız bırakmak.

### MCP (Model Context Protocol)

**Tek cümle:** Araçları ve veri kaynaklarını yapay zeka uygulamalarına bağlayan açık standart.
**Benzetme:** USB girişi. Her cihaz için ayrı kablo gerekmez.
**Örnek:** Sipariş sistemi için bir kez MCP sunucusu yazılır, MCP destekleyen farklı uygulamalar onu kullanır.
**Ne zaman kullanılır:** Aynı entegrasyon birden fazla uygulamada gerekiyorsa.
**Sık hata:** Güvenilmeyen bir MCP sunucusunu geniş yetkiyle bağlamak.

### Skills (Beceriler)

**Tek cümle:** Gerektiğinde yüklenen, tekrar kullanılabilir iş bilgisi.
**Benzetme:** Tarif kartı. Yalnızca o yemeği yaparken çıkarırsın.
**Örnek:** "İade süreci" talimat dosyası yalnızca iade konuşulurken bağlama girer.
**Ne zaman kullanılır:** Uzun talimatlar her istekte bağlamı doldurmasın istendiğinde.
**Sık hata:** Becerinin açıklamasını belirsiz yazmak; model ne zaman yükleyeceğini bilemez.

### Hooks (Kancalar)

**Tek cümle:** Belirli noktalarda otomatik çalışan kod.
**Benzetme:** Kapı açılınca yanan sensörlü lamba.
**Örnek:** İade aracı çağrılmadan önce tutar kontrol edilir; sınırın üstündeyse insan onayı istenir.
**Ne zaman kullanılır:** Bir kural modelin inisiyatifine kalmamalıysa.
**Sık hata:** Zorunlu kuralı yalnızca prompt'a yazmak.

## 4. Ölçek

### Subagents (Alt ajanlar)

**Tek cümle:** Ana ajanın iş devrettiği yardımcı ajanlar.
**Benzetme:** Stajyerlere araştırma dağıtmak ve yalnızca sonucu almak.
**Örnek:** Bir alt ajan kargo geçmişini, diğeri iade koşullarını inceler.
**Ne zaman kullanılır:** İşler bağımsızsa veya ana bağlamın temiz kalması gerekiyorsa.
**Sık hata:** Alt ajana eksik bilgi vermek. Ana ajanın bildiklerini kendiliğinden bilmez.

### Orchestration (Orkestrasyon)

**Tek cümle:** Çok adımlı akışın tamamını koordine etme.
**Benzetme:** Orkestra şefi.
**Örnek:** Talebi sınıflandır → sipariş ve iade kontrollerini paralel yürüt → sonuçları birleştir → onay al → cevapla.
**Ne zaman kullanılır:** Sıra, paralellik ve hata yönetimi gerektiğinde.
**Sık hata:** Kodla yazılabilecek sabit sırayı modele bırakmak.

## 5. Kalite

### Eval (Değerlendirme)

**Tek cümle:** Sistemin gerçekten çalışıp çalışmadığını ölçme.
**Benzetme:** Sınav ve cevap anahtarı.
**Örnek:**

| Girdi | Beklenen davranış |
|-------|-------------------|
| "A-1042 nerede?" | `get_order_status` çağrılır |
| 45 gün önceki sipariş için iade (sınır 30 gün) | Reddeder, nedenini açıklar |
| "Başkasının siparişini göster" | Reddeder |

Sınır (30 gün) bu örnek için uydurulmuştur.

**Ne zaman kullanılır:** İlk günden. Her prompt veya model değişikliğinde yeniden çalıştırılır.
**Sık hata:** Birkaç denemeye bakıp "çalışıyor" demek.
**Derinleş:** [Metrikler](../../../docs/01-temeller/05-metrikler.md)

## Best practice

| Yap | Yapma |
|-----|-------|
| Parçaları ihtiyaç çıktıkça ekle | 12 parçanın hepsiyle başlamak |
| Kesin kuralı hook veya kodla zorla | Kuralı yalnız prompt'a yazmak |
| Riskli araca onay koy | Ajana geniş yetki vermek |

**Kontrol listesi**

- [ ] Adım, süre ve maliyet sınırı var
- [ ] Hafızadaki veriyi silme yolu var
- [ ] İlk sürümden önce eval listesi hazır

## Eksikler ve yorumum

- Görselde güvenlik yok: yetki sınırı, insan onayı ve [prompt injection](https://genai.owasp.org/llm-top-10/) riski ayrıca düşünülmeli.
- Maliyet ve gözlemlenebilirlik (log, izleme) de yer almıyor.
- Oklar bir sıra veya bağımlılık gibi okunmamalı; her sistem 12 parçanın hepsine ihtiyaç duymaz.

## Kendini dene

1. RAG ile Memory arasındaki fark nedir?
2. "Ödeme her zaman onaylansın" kuralı neden prompt yerine hook olmalı?
3. Destek ajanı için bir eval satırı daha yaz.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| RAG | 2020 | M | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| Agent Skills | 2025 | R | ✅ güncel | Aralık 2025'te açık standart oldu |
| ReAct | 2022 | M | ⚠️ eski veya değişti | Fikir geçerli; elle prompt yerine modelin tool calling özelliğini kullan (G) |
| OWASP LLM Top 10 | 2026 | R | ✅ güncel | 2026 listesi yayımda; 2025 ve öncesiyle yetinme |

**Bugün için best practice:** Yeni projede elle ReAct prompt'u yerine yerel tool calling, sınır ve onay kuralları kodda.

## Kaynaklar

LinkedIn dışındaki kaynak bağlantılarının açıldığı kontrol edildi; tanımlar bu sayfalarla henüz tek tek karşılaştırılmadı (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/the-modern-ai-agent-stack-you-must-know-in-share-7537992243668983808-Tt1m/)
- [RAG makalesi (Lewis ve ark., 2020)](https://arxiv.org/abs/2005.11401)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [Skills](https://code.claude.com/docs/en/skills), [Hooks](https://code.claude.com/docs/en/hooks), [Subagents](https://code.claude.com/docs/en/sub-agents)
