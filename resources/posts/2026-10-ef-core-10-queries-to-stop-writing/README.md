---
title: EF Core 10'da Yazmayı Bırakman Gereken 7 Sorgu
original_title: EF Core 10 - 7 Queries Developers Should Stop Writing
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7513883259953524736"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7513883259953524736/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, csharp, efcore, database, performance]
status: draft
---

# EF Core 10: 7 Sorgu Alışkanlığı

## Kısa özet

İki ana fikir: **işi veritabanına bırak** ve **ihtiyacın olandan fazlasını belleğe çekme**.

Görsel (yalnızca yerelde): [source.png](source.png)

## 7 madde

| # | Yapma | Yap | Dikkat |
|---|-------|-----|--------|
| 1 | Salt okunur ekranda bütün entity'yi yükleme | `Select` ile yalnız gereken kolonlar | Anonim tipe `Select` yapınca `AsNoTracking()` gereksizdir; entity okurken işe yarar |
| 2 | `Where`/`Select` öncesi `ToListAsync()` | Filtreyi önce yaz, `ToListAsync()` en sonda | Aksi halde bütün tablo belleğe gelir |
| 3 | Döngü içinde navigation okuma | `Select` ile projeksiyon veya `Include` | Aşağıdaki nota bak |
| 4 | Güncellemek için satırları tek tek yükleme | `ExecuteUpdateAsync` | Change tracker'ı atlar |
| 5 | Silmek için önce yükleme | `ExecuteDeleteAsync` | Gerçekten siler |
| 6 | `GroupJoin` + `SelectMany` + `DefaultIfEmpty` | `LeftJoin` (.NET 10) | Eşleşmeyen satır için `null` kontrolü |
| 7 | Tek büyük global filtre | Adlandırılmış filtreler | Filtreleri ayrı ayrı kapatabilirsin |

## Örnekler

```csharp
// 1-2: filtrele ve seç, sonra çek
var aktif = await db.Customers
    .Where(c => c.IsActive)
    .Select(c => new { c.Id, c.Name })
    .ToListAsync();

// 3: tek sorgu
var satirlar = await db.Orders
    .Select(o => new { o.Id, Ad = o.Customer == null ? "N/A" : o.Customer.Name })
    .ToListAsync();

// 4: tek UPDATE
await db.Products.Where(p => p.IsActive)
    .ExecuteUpdateAsync(s => s.SetProperty(p => p.Price, p => p.Price * 1.1m));

// 5: tek DELETE
await db.Orders.Where(o => o.OrderDate < sinir).ExecuteDeleteAsync();

// 6: left join
var liste = await db.Orders
    .LeftJoin(db.Customers, o => o.CustomerId, c => c.Id,
              (o, c) => new { o.Id, Ad = c == null ? "N/A" : c.Name })
    .ToListAsync();

// 7: adlandırılmış filtre
b.Entity<Order>()
    .HasQueryFilter("SoftDelete", o => !o.IsDeleted)
    .HasQueryFilter("Tenant", o => o.TenantId == _tenantId);

var silinenlerDahil = await db.Orders.IgnoreQueryFilters(["SoftDelete"]).ToListAsync();
```

Bunlar parçalardır. Çalışan hali: [examples/ef-queries.cs](examples/ef-queries.cs)

```bash
dotnet run examples/ef-queries.cs
```

## Denemede görülenler

SQLite ile çalıştırıldı (1-2 numaralı maddeler denenmedi):

| Deney | Sonuç |
|-------|-------|
| `Include` olmadan `order.Customer` | 3 satırın 3'ünde `null` |
| Projeksiyon | 1 sorgu |
| Filtreler açık / `SoftDelete` kapalı / hepsi kapalı | 3 / 4 / 5 satır |
| `ExecuteUpdate` sonrası daha önce yüklenen nesne | Bellekte 300, veritabanında 301 |
| `ExecuteDelete` | Global filtreleri uyguladı: gizli satırlar silinmedi |

## Best practice

| Yap | Yapma |
|-----|-------|
| Üretilen SQL'i logdan kontrol et | Performansı tahmin etmek |
| Toplu işlemde etkilenen satır sayısını doğrula | Koşulsuz `ExecuteDelete` çalıştırmak |
| Kapatacağın filtrenin adını ver | Parametresiz `IgnoreQueryFilters()` |

**Kontrol listesi**

- [ ] Sık sorguların indeksi var
- [ ] Liste uçlarında sayfalama var
- [ ] Kiracı ve soft delete davranışı testli

## Görselle ilgili notlar

- **3 numara eksik anlatılmış.** N+1 ancak lazy loading açıksa (veya döngüde elle sorgu atılıyorsa) olur. Kapalıysa `order.Customer` boş gelir ve `.Name` `NullReferenceException` fırlatır.
- **4 ve 5 aynı davranış değildir.** `SaveChanges` çalışmadığı için ona bağlı interceptor, denetim kaydı ve eşzamanlılık kontrolü devreye girmez. İşlem hemen uygulanır.
- **5 ve soft delete:** `ExecuteDelete` satırı gerçekten siler; yumuşak silme istiyorsan `ExecuteUpdate` ile bayrağı işaretle.
- **6'da iki örnek farklı:** "yanlış" kod eşleşmeyene `"N/A"` veriyor, "doğru" kod `c.Name` ile `null` döndürüyor.
- **7'de çok kiracılı sistemde** `IgnoreQueryFilters()` parametresiz çağrılırsa kiracı filtresi de kalkar. Yalnızca gereken filtrenin adını ver.

## Kendini dene

1. Örnekte `IgnoreQueryFilters(["Tenant"])` kaç satır döndürür?
2. `ExecuteUpdate` sonrası bellekteki nesneyi nasıl tazelersin?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| EF Core 10 | 2025 | R | ✅ güncel | Desteklenir. En yeni sürüm EF Core 11 (Kasım 2026) |
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| Görseldeki N+1 örneği | - | T | ❌ hatalı | Lazy loading kapalıysa N+1 değil, null hatası olur (denendi) |

**Bugün için best practice:** Örnek EF Core 11 ile de çalıştırıldı, sonuçlar aynı. Yedi alışkanlık EF Core 11'de de geçerli kabul edilebilir; yeni projede 11'in yeniliklerine de bak.

## Kaynaklar

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7513883259953524736/)
- [EF Core 10 yenilikleri](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-10.0/whatsnew), [ExecuteUpdate ve ExecuteDelete](https://learn.microsoft.com/en-us/ef/core/saving/execute-insert-update-delete)

Deney tablosu 2026-12-29'da çalıştırıldı; kalan açıklamalar belgelerle tek tek karşılaştırılmadı (`status: draft`).
