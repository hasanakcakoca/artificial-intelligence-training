---
title: AI Ajanı ve AI İş Akışı Farkı
original_title: AI Agent vs AI Workflow
type: post
platform: linkedin
shared_by:
author:
source_id: "7521191854588211202"
source_url: https://www.linkedin.com/posts/ai-agents-and-ai-workflows-are-not-the-same-share-7521191854588211202-Nyt8/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [agent, workflow, orchestration, automation]
status: verified
---

# AI Ajanı ve AI İş Akışı

## Kısa özet

**İş akışında** adımları sen belirlersin, model yalnızca bazı adımların içinde çalışır. **Ajanda** bir sonraki adıma model karar verir. Fark şu soruda: **kontrol akışı kimde?**

Görsel (yalnızca yerelde): [source.png](source.png)

## Karşılaştırma

| | İş akışı | Ajan |
|---|----------|------|
| Adımları kim seçer | Kod | Model |
| Öngörülebilirlik | Yüksek | Düşük |
| Maliyet ve süre | Tahmin edilebilir | Değişken |
| Hata ayıklama | Kolay | Adım izleme gerekir |
| Uygun iş | Adımları belli | Açık uçlu |

```mermaid
flowchart LR
  subgraph W[İş akışı]
    a[Girdi] --> b[Sınıflandır] --> c[Kontrol et] --> d[Cevapla]
  end
  subgraph G[Ajan]
    h[Hedef] --> m{Model karar verir}
    m --> t[Araç] --> m
    m --> s[Bitti]
  end
```

## Aynı iş, iki yol

Senaryo: iade talebi. Aşağıdaki `llm` sahte bir fonksiyondur; kod model olmadan çalışır.

```python
ORDERS = {"A-1042": {"gun": 10}, "A-2000": {"gun": 45}}


def llm(prompt):  # gerçek uygulamada model çağrısı
    metin = prompt.replace("İ", "i").lower()      # "İ".lower() tek başına "i" vermez
    return "iade" if "iade" in metin else "diger"


def is_akisi(mesaj, siparis_no):
    if llm(f"Sınıflandır: {mesaj}") != "iade":      # 1. adım: model
        return "İnsana yönlendirildi"
    order = ORDERS.get(siparis_no)                   # 2. adım: kod
    if order is None:
        return "Sipariş bulunamadı"
    return "İade açıldı" if order["gun"] <= 14 else "Süre dolmuş"   # 3. adım: kural


print(is_akisi("İade etmek istiyorum", "A-1042"))
print(is_akisi("İade etmek istiyorum", "A-2000"))
```

Ajan yolunda sıra yazılmaz; hedef ve araçlar verilir:

```python
while adim < EN_FAZLA_ADIM:                 # sözde kod
    cevap = model(mesajlar, araclar)        # hangi araç? model seçer
    if not cevap.tool_calls:
        break
    mesajlar += calistir(cevap.tool_calls)
    adim += 1
```

## Sık kullanılan akış kalıpları

| Kalıp | Ne yapar | Örnek |
|-------|----------|-------|
| Prompt chaining | Adım çıktısını sonrakine verir | Taslak yaz, sonra çevir |
| Routing | Girdiye göre yol seçer | İade mi, teknik destek mi |
| Parallelization | İşleri aynı anda yürütür | Stok ve ödeme kontrolü |
| Orchestrator-workers | Bir model işi bölüp dağıtır | Çok kaynaklı araştırma |
| Evaluator-optimizer | Biri üretir, biri denetler | Cevabı politikaya göre düzeltme |

## Birlikte kullanım

Kesin kurallar akışta, belirsiz kısım ajanda kalsın: akış kimliği doğrular → ajan sorunu araştırır → akış tutar sınırını kontrol eder → insan onaylar.

**Seçim:** Adımları kâğıda çizebiliyorsan iş akışı kur. Ajanı, çizemediğin ve sonucunu ölçebildiğin işe ayır.

## Best practice

| Yap | Yapma |
|-----|-------|
| Adımlar belliyse iş akışı kur | Sabit sırayı modele bırakmak |
| Belirsiz kısmı ajana, kuralı koda ver | Tutar sınırını modele hesaplatmak |
| Ajan döngüsüne üst sınır koy | Sınırsız döngü |

**Kontrol listesi**

- [ ] Her adımın hata durumu tanımlı
- [ ] Tekrar çalışan adım zarar vermiyor
- [ ] Akış ve ajan aynı testlerle karşılaştırıldı

## Görseldeki sadeleştirmeler

- **İş akışı "deterministic" sayılmaz** (içinde model adımı varsa). Sıra sabittir, model çıktısı değişebilir.
- **İş akışı düz bir çizgi olmak zorunda değil**; dallanabilir ve döngü içerebilir.
- **AutoGen arşivlendi**; yeni işte devamı olan [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) kullanılır.
- **Araç adı türü belirlemez.** LangGraph ile iş akışı da ajan da kurulabilir.

## Kendini dene

1. Günlük satış raporu için hangisi? Neden?
2. Yukarıdaki `is_akisi` fonksiyonuna insan onayı adımı ekle.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| ReAct | 2022 | M | ⚠️ eski veya değişti | Fikir geçerli; elle prompt yerine modelin tool calling özelliğini kullan (G) |
| AutoGen | 2023 | D | ⚠️ eski veya değişti | Arşivlendi. Yerine Microsoft Agent Framework |
| Microsoft Agent Framework | 2025 | D | ✅ güncel |  |
| LangChain | 2022 | D | ✅ güncel | Eski 'Chains' kullanımı yerine ajan veya LangGraph (G) |
| LangGraph | 2023 | D | ✅ güncel |  |
| CrewAI | 2023 | D | ✅ güncel |  |
| Apache Airflow | 2015 | D | ✅ güncel |  |

**Bugün için best practice:** AutoGen yerine Agent Framework veya LangGraph; adımlar belliyse düz kod veya iş akışı.

## Kaynaklar

**Doğrulama (2026-12-29):** İş akışı ve ajan tanımları, beş akış kalıbının adları, durma koşulu ve maliyet-gecikme dengesi resmi kaynaklarla karşılaştırıldı. Örnekler ve best practice maddeleri editoryaldir. LinkedIn sayfası açılmadı.

- [Orijinal paylaşım](https://www.linkedin.com/posts/ai-agents-and-ai-workflows-are-not-the-same-share-7521191854588211202-Nyt8/)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- İlgili kayıtlar: [Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md), [Araç haritası](../2026-12-modern-ai-ecosystem-tools/README.md)
