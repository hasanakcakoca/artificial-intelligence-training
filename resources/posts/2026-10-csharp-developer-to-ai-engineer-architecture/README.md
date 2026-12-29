---
title: C# Geliştiricisinden AI Mühendisine - Uygulama Mimarisi
original_title: From C# Developer to AI Engineer
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7519286728717889536"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:40717-7519286728717889536/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, csharp, architecture, agent, mcp, a2a, rag]
status: draft
---

# C# ile AI Uygulaması Mimarisi

## Kısa özet

.NET becerilerin durur; üzerine AI yetenekleri eklenir. Bu paylaşımın yeni katkısı bir **e-ticaret mimarisi**. Öğrenme sırası için: [.NET yol haritası](../2026-10-dotnet-developer-to-ai-engineer/README.md), [Python ne kadar](../2026-10-how-much-python-for-dotnet-developers/README.md).

Görsel (yalnızca yerelde): [source.png](source.png)

## Mimari

```mermaid
flowchart LR
  UI[React] --> API[.NET API - modüler monolit]
  API --> AI[IChatClient] --> LLM[(Model)]
  API --> RAG[RAG] --> PG[(PostgreSQL + pgvector)]
  API --> AG[Ajan] --> T[Araçlar veya MCP] --> ERP[Sipariş, stok, ödeme]
  API --> OBS[Log ve izleme]
```

| Katman | Görevi | Örnek |
|--------|--------|-------|
| Arayüz | Sohbet, arama, sipariş takibi | React |
| API ve iş kuralları | Kimlik, yetki, doğrulama | ASP.NET Core |
| AI soyutlaması | Model sağlayıcıyı değiştirebilmek | `Microsoft.Extensions.AI`, `IChatClient` |
| Veri | İlişkisel veri ve vektör | PostgreSQL, pgvector |
| Entegrasyon | Kurumsal sistemlere erişim | Araçlar, MCP |

**Modüler monolit:** tek uygulama, içinde sınırları net modüller. Başlamak için mikroservisten kolaydır.

## Çalışan örnek: C# ile tool calling

Ollama'da `qwen3:8b` kurulu olmalı. `arac.cs` adıyla kaydet, `dotnet run arac.cs` ile çalıştır (.NET 10 veya üzeri).

```csharp
#:package Microsoft.Extensions.AI@11.*
#:package OllamaSharp@5.*
#:property PublishAot=false
using System.ComponentModel;
using Microsoft.Extensions.AI;
using OllamaSharp;

[Description("Bir siparişin kargo durumunu döndürür.")]
static string SiparisDurumu([Description("Sipariş numarası")] string no)
{
    Console.WriteLine($"[araç çağrıldı: {no}]");
    return no == "A-1042" ? "Kargoda, yarın teslim" : "Sipariş bulunamadı";
}

IChatClient client = new ChatClientBuilder(
        new OllamaApiClient(new Uri("http://127.0.0.1:11434"), "qwen3:8b"))
    .UseFunctionInvocation()      // araç döngüsünü kütüphane yürütür
    .Build();

var cevap = await client.GetResponseAsync(
    "A-1042 numaralı siparişim nerede? Kısa cevap ver.",
    new ChatOptions { Tools = [AIFunctionFactory.Create(SiparisDurumu)] });

Console.WriteLine(cevap.Text);
```

Denemede alınan çıktı (model cevabının sözcükleri her seferinde değişebilir):

```text
[araç çağrıldı: A-1042]
Sipariş numarası A-1042 olan ürün kargoda ve yarın teslim edilecek.
```

**Gerçek sistemde:** araç, siparişin o an oturum açan kullanıcıya ait olduğunu kendisi kontrol etmeli. Sipariş numarasını model üretir; yetki kontrolü modele bırakılamaz.

## MCP ve A2A nerede?

| Soru | Cevap |
|------|-------|
| Araçlar aynı uygulamada mı? | Yukarıdaki gibi doğrudan fonksiyon yeter |
| Aynı araçları başka AI uygulamaları da kullanacak mı? | [MCP](../2026-11-mcp-vs-api/README.md) |
| Ajanlar ayrı ekiplerin ayrı servisleri mi? | A2A |

## Best practice

| Yap | Yapma |
|-----|-------|
| Modüler monolit ve `IChatClient` ile başla | Baştan A2A ve mikroservis |
| Yetkiyi aracın içinde kontrol et | Modelin verdiği sipariş numarasına güvenmek |
| Canlı veriyi araçtan al | Stok bilgisini RAG'a koymak |

**Kontrol listesi**

- [ ] Araç döngüsünde adım sınırı var
- [ ] Model çağrısında zaman aşımı var
- [ ] Token ve süre izleniyor

## Görselle ilgili notlar

- **Modüler monolit içinde A2A gerekmez.** Aynı süreçteki ajanlar doğrudan kodla haberleşir; protokol ayrı servisler içindir.
- **Supervisor ve dört ajan ilk sürüm için fazladır.** Tek ajan ve 4-5 araçla başla, eval sonucu gerektirirse böl.
- Stok ve sipariş gibi canlı veriyi RAG'a koyma; araçla sorgula. RAG politika ve doküman içindir.

## Kendini dene

1. `IadeAc` adında ikinci bir araç ekle. Onay adımını nereye koyarsın?
2. Başka bir sipariş numarası sor; model ne cevap veriyor?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| Microsoft Agent Framework | 2025 | D | ✅ güncel |  |
| A2A | 2025 | R | ✅ güncel |  |
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| pgvector | 2021 | D | ✅ güncel |  |

**Bugün için best practice:** `IChatClient` soyutlaması güncel yaklaşım; çok ajan gerekirse Agent Framework.

## Kaynaklar

Kod örneği 2026-12-29'da `qwen3:8b` ile çalıştırıldı; mimari açıklamaları genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:40717-7519286728717889536/)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/en-us/dotnet/ai/microsoft-extensions-ai), [OllamaSharp](https://github.com/awaescher/OllamaSharp)
