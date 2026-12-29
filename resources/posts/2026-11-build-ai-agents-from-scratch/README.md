---
title: Sıfırdan AI Ajanı Kurmak - 10 Adım
original_title: How to Build AI Agents from Scratch
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7524852625066860544"
source_url: https://www.linkedin.com/posts/thats-exactly-how-you-build-ai-agents-in-share-7524852625066860544-X4Jw/
published_at: 2026-11
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [agent, structured-output, tools, memory, eval]
status: draft
---

# Sıfırdan AI Ajanı Kurmak

## Kısa özet

Görsel, bir ajanı amaçtan ürüne 10 adımda kurmayı anlatıyor. En önemli nokta görselde en sonda: **değerlendirme baştan başlar.** Her adımdan sonra ölçebildiğin en küçük sürümü çalıştır.

Görsel (yalnızca yerelde): [source.png](source.png)

## Adımlar

Senaryo: **e-ticaret destek ajanı**.

| # | Adım | Soru veya iş | Örnek | Gerekli mi? |
|---|------|--------------|-------|-------------|
| 1 | Rol ve amaç | Kime, ne için, ne üretecek? | "Müşterinin iade sorusunu yanıtlar" | Evet |
| 2 | Yapılı girdi ve çıktı | Serbest metin yerine şema | `karar`, `gerekce` alanları | Evet |
| 3 | Davranış ve bağlantı | Sistem talimatı, araç bağlantısı | "Emin değilsen insana devret"; MCP | Talimat evet, MCP isteğe bağlı |
| 4 | Akıl yürütme ve araçlar | Araç çağırma döngüsü | `siparis_getir` | Evet |
| 5 | Çok ajanlı yapı | İş bölümü | Araştırmacı ve raporlayıcı | Çoğunlukla hayır |
| 6 | Hafıza ve RAG | Ne hatırlanacak, neye bakılacak? | İade politikası | İhtiyaca göre |
| 7 | Ses ve görüntü | Ek yetenek | Hasar fotoğrafı | İsteğe bağlı |
| 8 | Çıktıyı sunma | Okunur ve işlenebilir biçim | JSON ve kısa metin | Evet |
| 9 | Arayüz | Kullanıcının dokunduğu yer | Streamlit, Gradio | Kullanıcı varsa |
| 10 | Değerlendirme ve izleme | Test seti ve loglar | 20 örnek soru | Evet, en baştan |

Önerilen sıra: **1 → 10 (küçük test seti) → 2 → 4**, sonra yalnızca ihtiyaç duyulanlar.

## İskelet örnek: 1, 2, 4 ve 10. adımlar

`sahte_model` gerçek model yerine geçer; böylece döngü model olmadan çalışır.

```python
from typing import Literal

from pydantic import BaseModel


class Cevap(BaseModel):                       # adım 2: çıktı şeması
    karar: Literal["uygun", "uygun_degil", "insana_devret"]
    gerekce: str


SIPARISLER = {"A-1042": 10, "A-2000": 45}     # teslimden beri geçen gün


def siparis_getir(no):                        # adım 4: araç
    return SIPARISLER.get(no)


def sahte_model(no, gozlem):
    if gozlem == "yok":                       # henüz araç çağrılmadı
        return {"arac": "siparis_getir", "no": no}
    if gozlem is None:
        return {"karar": "insana_devret", "gerekce": "Sipariş bulunamadı"}
    karar = "uygun" if gozlem <= 14 else "uygun_degil"
    return {"karar": karar, "gerekce": f"Teslimden {gozlem} gün geçmiş, sınır 14"}


def ajan(no, en_fazla_adim=3):                # adım 1: tek ve net görev
    gozlem = "yok"
    for _ in range(en_fazla_adim):
        yanit = sahte_model(no, gozlem)
        if "arac" in yanit:
            gozlem = siparis_getir(yanit["no"])
            continue
        return Cevap.model_validate(yanit)    # şemaya uymayan çıktı hata verir
    return Cevap(karar="insana_devret", gerekce="Adım sınırı aşıldı")


TESTLER = {"A-1042": "uygun", "A-2000": "uygun_degil", "X-1": "insana_devret"}  # adım 10

for no, beklenen in TESTLER.items():
    sonuc = ajan(no)
    print(no, sonuc.karar, "OK" if sonuc.karar == beklenen else "HATA")
```

Gerçek modele geçerken yalnızca `sahte_model` değişir. Bu depoda modeller [Ollama](https://ollama.com) ile yerelde çalışıyor.

## Depodaki karşılıkları

| Adım | Nerede bakılır |
|------|----------------|
| RAG | [Doküman sohbet](../../../projects/dokuman-sohbet/README.md) |
| Görüntü | [Görüntü tanıma](../../../projects/goruntu-tanima/README.md) |
| Sunum | [ML API (FastAPI)](../../../services/ml-api/README.md) |
| Değerlendirme | [Metrikler](../../../docs/01-temeller/05-metrikler.md) |

## Best practice

| Yap | Yapma |
|-----|-------|
| Test setini ilk adımda yaz | Değerlendirmeyi en sona bırakmak |
| Çıktıyı şemayla doğrula | Serbest metni ayrıştırmaya çalışmak |
| Tek ajanla başla | Baştan çok ajan kurmak |

**Kontrol listesi**

- [ ] Rol ve kapsam dışı işler yazılı
- [ ] Araçlar dar ve amaca özel
- [ ] Loglardan bir hatayı izleyebiliyorum

## Görselde dikkat edilmesi gerekenler

- **Prompt tuning ve prefix tuning prompt yazmak değildir.** Eğitim yöntemleridir ve model ağırlıklarına erişim ister; kapalı model API'lerinde bunları kendin uygulayamazsın. Sistem talimatı ve örneklerle başla.
- **FastAPI arayüz kütüphanesi değildir.** Arka uç (API) kurar; arayüz için Gradio veya Streamlit kullanılır.
- **Chain-of-Thought'u elle kurmak çoğu zaman gereksizdir;** akıl yürütme modelleri bunu kendileri yapar.
- **Tıbbi röntgen örneği yüksek risklidir.** Klinik kullanım uzman denetimi ve yasal onay gerektirir; öğrenme projesi olarak seçme.
- Güvenlik adımı yok: araç yetkisi, insan onayı ve prompt injection ayrıca düşünülmeli.

## Kendini dene

1. `TESTLER` listesine tam 14. gün için bir durum ekle.
2. `en_fazla_adim=1` yaparsan ne olur, neden?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| Chain-of-Thought | 2022 | M | ⚠️ eski veya değişti | Akıl yürütme modellerinde elle kurmak çoğu zaman gereksiz (G) |
| ReAct | 2022 | M | ⚠️ eski veya değişti | Fikir geçerli; elle prompt yerine modelin tool calling özelliğini kullan (G) |
| Prefix ve prompt tuning | 2021 | M | ✅ güncel | Eğitim yöntemidir; kapalı API'lerde uygulayamazsın |
| Görselde prompt tuning 'prompt yazma' gibi sunulmuş | 2021 | M | ❌ hatalı | Eğitim yöntemidir |
| Görselde FastAPI arayüz aracı gibi sunulmuş | - | G | ❌ hatalı | FastAPI arka uç kütüphanesidir |
| OpenAI Agents SDK | 2025 | D | ✅ güncel |  |
| CrewAI | 2023 | D | ✅ güncel |  |
| LangGraph | 2023 | D | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |

**Bugün için best practice:** Sistem talimatı, şemalı çıktı, yerel tool calling ve eval ile başla.

## Kaynaklar

Açıklamalar genel bilgiye dayanır, resmi belgelerle karşılaştırılmadı (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/thats-exactly-how-you-build-ai-agents-in-share-7524852625066860544-X4Jw/)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [Pydantic](https://docs.pydantic.dev)
- İlgili kayıtlar: [Ajan ve iş akışı](../2026-10-ai-agent-vs-workflow/README.md), [Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md), [MCP ve API](../2026-11-mcp-vs-api/README.md)
