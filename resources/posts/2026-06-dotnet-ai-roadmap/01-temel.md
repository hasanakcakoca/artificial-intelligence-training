# 1. Temel (Foundation)

[Dizin](README.md) · Sonraki: [Mimari](02-mimari.md)

AI özelliği sonunda bir API'nin arkasında çalışır. API zayıfsa model iyi olsa da sistem kötüdür.

## Konular

| Konu | Bilmen gereken | Sık hata |
|------|----------------|----------|
| C# derinlemesine | `async/await`, `CancellationToken`, record, generic, LINQ, nullable | `.Result` veya `.Wait()` ile bloklamak |
| ASP.NET Core | Minimal API, middleware, DI, yapılandırma, hata biçimi | Her şeyi endpoint içine yazmak |
| EF Core | Sorgu üretimi, izleme, migration | Bütün tabloyu belleğe çekmek ([7 madde](../2026-10-ef-core-10-queries-to-stop-writing/README.md)) |
| SQL Server | İndeks, transaction, sorgu planı | İndekssiz arama, parametresiz SQL |
| RESTful API | Kaynak adları, durum kodları, sayfalama, sürümleme, idempotency | Her hataya 200 dönmek |
| Kimlik ve yetki | Authentication (kimsin), authorization (ne yapabilirsin), OAuth/OIDC, JWT | Girişi kontrol edip kayıt sahipliğini unutmak |
| Önbellek (Redis) | Süre, geçersiz kılma, anahtar tasarımı | Kullanıcıya özel veriyi ortak anahtarla saklamak |

## AI ile bağlantısı

| Temel bilgi | AI'da nerede gerekir |
|-------------|----------------------|
| `CancellationToken` | Uzun model çağrısını iptal etmek |
| Yetkilendirme | Ajanın aracı yalnız kullanıcının verisine erişsin |
| Idempotency | Ajan aynı aracı iki kez çağırabilir |
| Önbellek | Tekrarlayan embedding ve cevapların maliyeti |

## Örnek

[examples/01_api.cs](examples/01_api.cs): API anahtarı, girdi doğrulama, önbellek.

```bash
dotnet run examples/01_api.cs
```

```text
anahtarsız : 401
geçersiz id: 400
1. istek   : {"id":1,"durum":"Kargoda"}
2. istek   : {"id":1,"durum":"Kargoda"}
veritabanı okuma sayısı: 1
```

İkinci istek önbellekten geldi. API anahtarı yalnızca örnektir; kullanıcı kimliği için OAuth/OIDC, sırlar için sır kasası kullan. `IMemoryCache` tek sunucu içindir; birden çok sunucuda Redis veya `HybridCache` düşün.

## Alıştırma

1. Sipariş sahipliği kontrolü ekle: başkasının siparişi 404 dönsün.
2. Sipariş güncellenince önbellek kaydını sil.
