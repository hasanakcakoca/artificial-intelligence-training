---
title: Üretime Hazır AI Ajanları (.NET, React, RAG, MCP, Azure) Yol Haritası
original_title: Build, Deploy & Master Production-Ready AI Agents with .NET 10, React, RAG, MCP and Azure
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7522191954714009600"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7522191954714009600/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [agent, dotnet, react, rag, mcp, azure, roadmap]
status: draft
---

# Üretime Hazır AI Ajanları: Yol Haritası

## Kısa özet

Bu paylaşım bir **kurs tanıtımıdır**. İçindeki konu sırası yine de iyi bir öğrenme listesi: önce yerelde çalışan tek bir ajan, sonra güvenlik, hafıza ve buluta taşıma. Kursu incelemedim; aşağıdaki açıklamalar görseldeki başlıklar üzerine genel bilgidir.

Görsel (yalnızca yerelde): [source.png](source.png)

## Bölüm 1: Çalışan bir ajan

| # | Konu | Ne öğrenirsin | Bu depoda |
|---|------|---------------|-----------|
| 1 | .NET 10 ve React temeli | Arka uç ve arayüz | [C# ile model](../../../docs/04-csharp-ve-rust/02-csharp.md), React (`apps/client`) |
| 2 | PostgreSQL ve Docker Compose | Yerel ortam | Compose var, veritabanı MongoDB |
| 3 | Ollama | Yerel model | Var |
| 4 | Prompt ve streaming | Cevabı parça parça gösterme | Yok (`ortak/ollama.py` içinde `stream: False`) |
| 5 | Bulut sağlayıcı (OpenAI) | Model sağlayıcıyı değiştirebilme | Yok |
| 6 | Tool calling | Ajanın eylem yapması | Yok |
| 7 | PDF ve pgvector ile RAG | Belge alma, vektör arama | [Doküman sohbet](../../../projects/dokuman-sohbet/README.md) (dosyada vektör) |
| 8 | Kaynak gösteren RAG | Cevabı kaynağa bağlama | Var: doküman sohbet `[1]`, `[2]` ile kaynak gösteriyor |
| 9 | MCP araçları | Standart bağlantı | Yok, bkz. [MCP ve API](../2026-11-mcp-vs-api/README.md) |
| 10-11 | Alışveriş ve destek ajanı, React arayüzü | Parçaları birleştirme | Yok |
| 12 | Test ve hata ayıklama | Ölçme | Kısmen (testler var) |

"Bu depoda" sütunu dosya adları ve README'ye bakan hızlı bir taramadır, kod incelemesi değildir.

## Bölüm 2: Üretime taşıma

| # | Konu | Açıklama |
|---|------|----------|
| 1 | JEV (Judge, Execute, Verify) | Eylemi önce değerlendir, uygula, sonucu doğrula. Yerleşik bir standart adı olarak bilmiyorum |
| 2 | Çoklu ajan | Yalnızca tek ajan yetmezse |
| 3 | Hafıza ve durum | Kısa ve uzun süreli bilgi |
| 4 | Human in the loop | Riskli işte insan onayı |
| 5 | AG-UI | Ajanı arayüze bağlayan olay tabanlı açık protokol |
| 6 | Güvenlik, eval, observability | Yetki, test, izleme |
| 7 | Yerel üretim benzeri ortam | Bütün servisleri birlikte çalıştırma |
| 8 | Azure AI Foundry | Güncel adı **Microsoft Foundry** |
| 9 | Azure yönetilen servisler | Veritabanı, sır yönetimi gibi hizmetler |
| 10 | AKS | Azure'da Kubernetes |

```mermaid
flowchart LR
  A[Yerel ajan] --> B[RAG ve araçlar] --> C[Onay, güvenlik, eval] --> D[Konteyner] --> E[Bulut]
```

## Örnek: değerlendir, uygula, doğrula

İade işlemi için C# örneği (`dotnet run iade.cs`, .NET 10 veya üzeri):

```csharp
var iadeler = new HashSet<string>();

string Degerlendir(decimal tutar) =>          // Judge: kural kodda, modelde değil
    tutar <= 0 ? "ret" : tutar <= 1000 ? "uygula" : "onay_iste";

string IadeYap(string siparis, decimal tutar, bool insanOnayi = false)
{
    var karar = Degerlendir(tutar);
    if (karar == "ret") return "Reddedildi";
    if (karar == "onay_iste" && !insanOnayi) return "İnsan onayı bekliyor";

    iadeler.Add(siparis);                      // Execute

    return iadeler.Contains(siparis)           // Verify
        ? "İade yapıldı" : "Doğrulanamadı";
}

Console.WriteLine(IadeYap("A-1042", 450m));
Console.WriteLine(IadeYap("A-2000", 2500m));
Console.WriteLine(IadeYap("A-2000", 2500m, insanOnayi: true));
```

Tutar sınırı uydurulmuştur. Gerçek sistemde doğrulama, ödeme servisinden kaydı tekrar okuyarak yapılır ve aynı iadenin iki kez çalışması engellenir.

## Best practice

| Yap | Yapma |
|-----|-------|
| Önce yerelde uçtan uca tek senaryo bitir | Baştan bulut ve AKS kurmak |
| Güvenlik ve eval'i ilk araçla başlat | İkinci faza ertelemek |
| İşlem sonucunu kayıttan doğrula | Modelin 'yaptım' demesine güvenmek |

**Kontrol listesi**

- [ ] Onay gerektiren işlemler listelendi
- [ ] Aynı işlem iki kez çalışmıyor
- [ ] Buluta geçmeden maliyet tahmini var

## Yorumum

- Sıra mantıklı; yine de **güvenlik ve eval ikinci bölüme bırakılmamalı**, ilk araçla birlikte başlamalı.
- AKS son adım ve çoğu küçük uygulama için gerekmez ([Docker ve Kubernetes](../2026-10-docker-vs-kubernetes/README.md)).
- Depoda en mantıklı sonraki adım: **tool calling yapan tek bir ajan** (Ollama ile).

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| Azure AI Foundry | 2024 | R | ⚠️ eski veya değişti | Yeni adı Microsoft Foundry (ad R, yıl G) |
| AG-UI | 2025 | D | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| pgvector | 2021 | D | ✅ güncel |  |
| Ollama | 2023 | D | ✅ güncel |  |
| JEV (Judge, Execute, Verify) | - | G | ❔ doğrulanamadı | Yerleşik bir standart olarak bulunamadı |

**Bugün için best practice:** Yeni üretim projesinde .NET 10 LTS güvenli seçim; en yeni özellik gerekiyorsa .NET 11. Portalda ve belgede 'Microsoft Foundry' adını ara.

## Kaynaklar

AG-UI tanımı ve Microsoft Foundry adı resmi sayfalardan kontrol edildi; kalan açıklamalar doğrulanmadı (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7522191954714009600/)
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui), [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/what-is-foundry)
