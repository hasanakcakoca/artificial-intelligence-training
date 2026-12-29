---
title: ".NET Geliştiricisinden AI Mühendisine: Eski Yol, Yeni Yol"
original_title: From .NET Developer to AI Engineer
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7470458021278806017"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7470458021278806017/
published_at: 2026-06
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, data-engineering, rag, chunking, roadmap]
status: draft
---

# Eski Yol, Yeni Yol ve Veri Köprüsü

## Kısa özet

Mesaj: eski becerilerini bırakmazsın, yükseltirsin; **her şey veriyle başlar**. Yol haritası kısmı için: [.NET yol haritası](../2026-10-dotnet-developer-to-ai-engineer/README.md). Bu kayıt eski ve yeni yolu karşılaştırır, sonra ikisi arasındaki köprüyü (belge hazırlama hattı) anlatır.

Görsel (yalnızca yerelde): [source.png](source.png)

## Eski yol ve yeni yol

| Eski yol (.NET geliştirici) | Yeni yol (AI mühendisi) | Ne değişiyor? |
|-----------------------------|-------------------------|---------------|
| C# | C# ve .NET | Temel aynı kalır |
| ASP.NET Core: web ve API | ASP.NET Core: akıllı servisler | API arkasına model ve araçlar eklenir |
| SQL Server: ilişkisel veri | Veri mühendisliği ve vektör veritabanı | SQL kalır; belgeler için arama eklenir |
| Mikroservis | Mikroservis ve bulut | Model çağrısının gecikme ve maliyeti hesaba girer |
| Docker, Kubernetes, bulut | Aynı altyapı | AI sisteminde de gerekir |
| Yok | RAG | Kendi verinle cevap üretme |
| Yok | AI ajanları | Plan yapma ve eylem |
| Mimar: ölçeklenen sistem | AI mimarı: akıllı sistem ve iş etkisi | Doğruluk ölçümü tasarımın parçası olur |

```mermaid
flowchart LR
  subgraph E[Eski yol]
    U1[Arayüz] --> A1[API] --> D1[(Veritabanı)]
  end
  subgraph Y[Yeni yol]
    U2[Arayüz] --> A2[API] --> AG[AI ajanı]
    AG --> R[RAG] --> V[(Vektör DB)]
    H[Belge hattı] --> V
    AG --> D2[(Veritabanı)]
  end
```

**Odak:** eski yolda performans, ölçek, güvenilirlik; yeni yolda bunlara doğruluk, bağlam, akıl yürütme ve iş etkisi **eklenir**.

**Aynı ekranda örnek (iade):** eski yolda kullanıcı formu doldurur, API veritabanına yazar. Yeni yolda "kulaklığımı iade etmek istiyorum" yazar; ajan siparişi bulur, politikayı arar, uygunsa onayla iade kaydını açar.

## Köprü: belge hazırlama hattı

```mermaid
flowchart LR
  A[Belge] --> B[Metin çıkarma] --> C[Temizleme] --> D[Parçalama] --> E[Embedding] --> F[(Depo)]
```

| Adım | İş | Sık sorun | Kontrol sorusu |
|------|----|-----------|----------------|
| Belge | PDF, fatura, sözleşme topla | Eski sürüm de indekste | Hangi sürüm geçerli? |
| Metin çıkarma | PDF'ten yazıya | Taranmış sayfada metin yok (OCR gerekir) | Çıktıyı gözle okudun mu? |
| Temizleme | Sayfa numarası, bölünmüş kelime | Tablo satırları karışır | Rakamlar doğru yerde mi? |
| Parçalama | Anlamlı bölümler | Cümle veya kural ikiye bölünür | Parça tek başına anlaşılıyor mu? |
| Embedding | Vektöre çevirme | Sorguda farklı model kullanma | Model adını sakladın mı? |
| Depo | Vektör ve üst veri | Kaynak bilgisi yok, yetki yok | Cevabın kaynağı gösterilebiliyor mu? |

## Çalışan örnek: temizle ve parçala

[examples/clean_and_chunk.py](examples/clean_and_chunk.py) (ek paket gerekmez):

```bash
uv run python examples/clean_and_chunk.py
```

12 kelimelik parçalar ve 4 kelime örtüşme ile çıktı:

```text
1. İADE POLİTİKASI Ürünler teslim tarihinden itibaren 14 gün içinde iade edilebilir. Açılmış
2. içinde iade edilebilir. Açılmış kulaklıklar hijyen nedeniyle iade alınmaz.
```

İlk parça kulaklık kuralını ortadan kesiyor; örtüşme sayesinde ikinci parçada kural tam. Gerçek belgede başlık ve paragraf sınırına göre bölmek daha iyidir. Temizleme kuralları bu örneğe özeldir; her belge türünde yeniden kontrol et.

**Depodaki gerçek uygulama:** [dokuman_sohbet/data.py](../../../projects/dokuman-sohbet/src/dokuman_sohbet/data.py) önce başlıklara, sonra paragraflara göre böler; PDF de okur. Metin temizleme adımı yoktur, iyi bir alıştırma olur.

## Best practice

| Yap | Yapma |
|-----|-------|
| Çıkarılan metni gözle kontrol et | PDF çıktısını doğrudan indekslemek |
| Her parçada kaynak, sürüm ve yetki sakla | Yalnız metin ve vektör saklamak |
| Hattı tekrar çalıştırılabilir yap | Elle tek seferlik temizlik |

**Kontrol listesi**

- [ ] Kişisel veri için karar verildi
- [ ] Silinen belge indeksten de siliniyor
- [ ] OCR gereken sayfalar tespit ediliyor

## Görselle ilgili notlar

- **"Eski yol" ile "yeni yol" karşıtlığı abartılı.** Performans, ölçek ve güvenilirlik AI sisteminde de gerekir.
- **Her veri parçalanıp vektöre çevrilmez.** Sipariş ve stok gibi kayıtlar SQL'de kalır, araçla sorgulanır.
- **Veri gizliliği görselde yok.** Sözleşme ve faturada kişisel veri olabilir; erişim yetkisi arama sırasında da uygulanmalı.
- **Vektör veritabanı ilk günden şart değil;** küçük koleksiyonda dosya yeter.

## Kendini dene

1. `boy` ve `ortusme` değerlerini değiştir; hangi ayarda kural bölünmüyor?
2. `temizle` fonksiyonunu depodaki `read` sonrasına eklemeyi dene.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| RAG | 2020 | M | ✅ güncel |  |
| Chroma | 2022 | D | ✅ güncel |  |
| OWASP LLM Top 10 | 2026 | R | ✅ güncel | 2026 listesi yayımda; 2025 ve öncesiyle yetinme |

**Bugün için best practice:** Belge hattında sürüm, yetki ve kişisel veri kuralı baştan olsun.

## Kaynaklar

Kod örneği 2026-12-29'da çalıştırıldı; diğer açıklamalar genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7470458021278806017/)
- İlgili: [RAG dersi](../../../docs/02-dil-modelleri/04-rag.md), [Anlamsal arama](../2026-07-sql-like-to-semantic-search/README.md)
