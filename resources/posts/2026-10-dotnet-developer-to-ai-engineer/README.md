---
title: .NET Geliştiricisinden AI/ML Mühendisine Yol Haritası
original_title: .NET Developer to AI/ML Engineer
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7518179034716016640"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7518179034716016640/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, csharp, python, ml, rag, agent, roadmap, career]
status: draft
---

# .NET Geliştiricisinden AI/ML Mühendisine

## Kısa özet

Ana fikir: **.NET'i bırakma, üzerine ekle.** C# ile uygulama kurma becerisi durur; yanına Python, temel makine öğrenmesi, LLM uygulamaları, ajanlar ve üretim disiplini eklenir. Paylaşımda mentorluk tanıtımı da var.

Görsel (yalnızca yerelde): [source.png](source.png)

## Aşamalar ve depodaki karşılıkları

```mermaid
flowchart LR
  A[1 .NET] --> B[2 Python] --> C[3 ML] --> D[4 LLM ve RAG] --> E[5 Ajan] --> F[6 Üretim]
```

| Aşama | Öğrenilecek | "Bunu yap" | Depoda başlangıç noktası |
|-------|-------------|------------|--------------------------|
| 1. .NET temeli | C#, ASP.NET Core, SQL, EF Core, Docker | Temiz bir web API | [C# rehberi](../../../docs/04-csharp-ve-rust/02-csharp.md). ASP.NET ve EF örneği bulmadım |
| 2. Python ve AI temeli | Python, NumPy, pandas, istatistik, prompt | Veri seti analizi | [Perceptron](../../../labs/01-perceptron/README.md), [NumPy ile ağ](../../../labs/02-sinir-agi-numpy/README.md) |
| 3. Geliştirici için ML | scikit-learn, ML.NET, değerlendirme, ONNX Runtime | Tahmin veya öneri uygulaması | [İade riski](../../../workspaces/examples/001-iade-riski/README.md), [ürün önerisi](../../../workspaces/examples/003-urun-onerisi/README.md). ML.NET yok, ONNX Runtime var |
| 4. LLM ve RAG | API, embedding, vektör arama | Belgeyle sohbet | [Doküman sohbet](../../../projects/dokuman-sohbet/README.md) |
| 5. Ajan, MCP, A2A | Tool calling, MCP, çok ajan, guardrails | Satış ve destek ajanı | Henüz yok |
| 6. Üretim mimarisi | İzleme, güvenlik, değerlendirme, bulut | Kurumsal platform | [Mimari](../../../docs/03-mimari/mimari.md) |

## Bir .NET geliştiricisi için asıl fark

| Alışık olduğun | AI tarafında |
|----------------|--------------|
| Aynı girdi aynı çıktı | Model çıktısı değişebilir |
| Birim testi: eşit mi? | Eval: yeterince iyi mi, yüzde kaçında? |
| Tip sistemi garanti verir | Çıktıyı şemayla doğrulaman gerekir |
| Hata istisna fırlatır | Yanlış cevap sessizce gelebilir |

## "Python ne zaman?"

| İş | Dil |
|----|-----|
| Model eğitmek, veri incelemek | Python |
| Eğitilmiş modeli ürüne koymak | C# (ONNX Runtime) |
| LLM API'li uygulama | İkisi de olur; ekibin dili |

Bu depo tam bu yolu gösteriyor: [Python'da eğit, ONNX'e çevir, C#'ta kullan](../../../workspaces/examples/README.md).

## İlerleme listesi

Kendi durumuna göre işaretle.

- [ ] Modelimi ASP.NET Core API arkasında sundum
- [ ] Bir veri setini pandas ile inceledim
- [ ] Bir modeli eğitip test verisinde ölçtüm
- [ ] ONNX modelini C#'ta çalıştırdım
- [ ] Kaynak gösteren bir RAG kurdum
- [ ] Araç çağıran bir ajan yazdım
- [ ] 20 soruluk bir eval listesiyle ajanı ölçtüm

## Best practice

| Yap | Yapma |
|-----|-------|
| Her aşamayı çalışan bir projeyle bitir | Yalnız kurs izlemek |
| Bildiğin .NET becerisinin üzerine ekle | Her şeye sıfırdan başlamak |
| Sonucu ölçmeyi öğren | Demo çalıştı diye yeterli saymak |

**Kontrol listesi**

- [ ] Bu aşama için tek bir hedef seçtim
- [ ] Projenin README ve testi var
- [ ] Takıldığım yeri not ettim

## Görselle ilgili notlar

- **A2A çoklu ajan ile aynı şey değildir.** A2A ajanların haberleşme protokolüdür; tek uygulama içindeki çoklu ajan için gerekmez.
- **ML.NET zorunlu değildir;** modeli Python'da eğitip C#'ta çalıştırmak da geçerli bir yoldur.
- Unvanlar ve "geleceğe dayanıklı kariyer" bir vaattir; iş piyasasını bu görsel kanıtlamaz.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| A2A | 2025 | R | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |

**Bugün için best practice:** .NET 10 LTS veya .NET 11; A2A yalnız ayrı servis ajanlarında.

## Kaynaklar

Açıklamalar genel bilgiye ve depodaki dosyaların hızlı taramasına dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7518179034716016640/)
- İlgili kayıt: [Üretime hazır ajanlar yol haritası](../2026-10-production-ready-ai-agents-dotnet/README.md)
