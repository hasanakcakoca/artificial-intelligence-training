# 2. Mimari (Architecture)

[Dizin](README.md) · Önceki: [Temel](01-temel.md) · Sonraki: [AI temelleri](03-ai-temelleri.md)

Hedef: ölçeklenebilir, dayanıklı ve bakımı yapılabilir sistem.

## Konular

| Konu | Tek cümle | Ne zaman | Ne zaman değil |
|------|-----------|----------|----------------|
| Clean Architecture | İş kuralı çerçeve ve veritabanından bağımsız | Uzun ömürlü, kuralı çok uygulama | Küçük CRUD |
| CQRS | Yazma ve okuma modellerini ayırma | İki tarafın ihtiyacı farklıysa | Ekranlar tabloyla bire bir |
| MediatR | İstek ile işleyici arasında aracı kütüphane | Ortak davranış zinciri isteniyorsa | Düz sınıf çağrısı yeterliyse; yeni sürümleri ticari lisanslı |
| Mikroservis | Bağımsız dağıtılan küçük servisler | Ayrı ekipler, ayrı ölçek | Tek ekip; önce modüler monolit |
| Olay güdümlü | Servisler olay yayınlayıp dinler | Gevşek bağ ve asenkron iş | Anında tutarlılık şartsa |
| Domain Driven Design | Model, iş dilini yansıtır | Karmaşık iş alanı | Veri giriş ekranları |
| Docker ve Kubernetes | Paketleme ve küme yönetimi | [Ayrı kayıt](../2026-10-docker-vs-kubernetes/README.md) | Tek sunucuda Kubernetes |

## Katmanlar

```mermaid
flowchart TB
  API[API] --> APP[Uygulama: komut ve sorgular]
  APP --> DOM[Domain: kurallar]
  INF[Altyapı: EF, model istemcisi, kuyruk] --> APP
  INF --> DOM
```

Bağımlılık içeri doğrudur. **Model istemcisi de altyapıdır:** iş kuralı hangi LLM'in kullanıldığını bilmez.

## Örnek

[examples/02_cqrs.cs](examples/02_cqrs.cs): MediatR olmadan CQRS; kural `Order` içinde.

```text
A-1: Talep alındı
A-2: İade süresi dolmuş
A-1: Zaten iade talebi var
OrderView { Id = A-1, ReturnRequested = True }
yayınlanan olay sayısı: 1
```

**Neden önemli:** aynı `RequestReturn` komutunu hem web formu hem AI ajanı çağırır; kural tek yerde kaldığı için ajan onu atlayamaz.

## Olay güdümlü yapıda dikkat

- Aynı olay iki kez gelebilir; işleyici tekrar çalışmaya dayanmalı.
- Veritabanı kaydı ile olay yayını birlikte başarısız olabilmeli (outbox deseni).

## Alıştırma

1. `CancelReturn` komutunu ekle.
2. `ReturnRequested` olayını dinleyip bildirim yazan bir işleyici ekle.
