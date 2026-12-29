---
title: Geliştiriciden AI Mimarına Yol Haritası
original_title: From Developer to AI Architect
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7472838138453745664"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7472838138453745664/
published_at: 2026-06
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [career, architecture, roadmap, dotnet, ai]
status: draft
---

# Geliştiriciden AI Mimarına

## Kısa özet

Yol haritasının ana fikri: büyüdükçe soru değişir. **"Nasıl kodlarım?" → "Nasıl çalışan bir sistem kurarım?" → "Bunu yapmalı mıyız, ne değer katar?"** Paylaşımda mentorluk tanıtımı da var.

Görsel (yalnızca yerelde): [source.png](source.png)

## Beş aşama

| Aşama | Odak | Sorduğun soru | Kanıtın |
|-------|------|---------------|---------|
| Yazılım geliştirici | Dil, API, SQL, Git, test | Bu problemi nasıl çözerim? | Çalışan bir uygulama |
| Kıdemli geliştirici | Tasarım, performans, güvenlik | Ekibin kodu sürdürülebilir mi? | İyileştirdiğin bir sistem |
| Teknik lider | Sistem tasarımı, teslimat, mentorluk | Ekip nasıl teslim eder? | Uçtan uca bir ürün |
| Çözüm mimarı | İş ihtiyacı, entegrasyon, maliyet | Bunu yapmalı mıyız? | Gerekçeli mimari kararlar |
| AI mimarı | LLM, RAG, ajan, MLOps | AI burada iş değeri katar mı? | Ölçülen bir AI sistemi |

Görseldeki yıl aralıkları (0-3, 3-6, ...) kural değildir; ilerlemeyi süre değil sorumluluk gösterir.

## Mimarın aracı: karar kaydı (ADR)

Mimarlık çoğu zaman diyagramdan önce **gerekçeli karar** yazmaktır. Örnek (rakamlar uydurulmuştur):

```markdown
# ADR 001: Destek asistanında RAG

## Bağlam
İade ve kargo politikası ayda birkaç kez değişiyor. Destek ekibi aynı soruları yanıtlıyor.

## Karar
Belgeler üzerinde RAG kurulacak. Fine-tuning yapılmayacak. İlk sürümde ajan yok.

## Gerekçe
Bilgi sık değişiyor; yanıtın kaynağı gösterilmeli.

## Sonuçlar
Belge güncelliğinden sorumlu biri gerekiyor. Yanlış parça getirme riski var.

## Başarı ölçütü
50 gerçek soruda en az 45 doğru cevap. Sağlanmazsa karar yeniden ele alınır.
```

## Öz değerlendirme

- [ ] Bir sistemi uçtan uca çizip anlatabiliyorum
- [ ] Bir teknoloji seçimini maliyetiyle birlikte savunabiliyorum
- [ ] "Bunu yapmayalım" dediğim ve gerekçelendirdiğim bir iş oldu
- [ ] Yazdığım bir karar kaydını ekip kullandı
- [ ] Bir AI çözümünü eval ile ölçtüm
- [ ] Birinin gelişmesine düzenli yardım ettim

## Depoda çalışılabilecekler

- [Mimari](../../../docs/03-mimari/mimari.md)
- [Mimari örneği ve tool calling](../2026-10-csharp-developer-to-ai-engineer-architecture/README.md)
- [Docker ve Kubernetes](../2026-10-docker-vs-kubernetes/README.md)

## Best practice

| Yap | Yapma |
|-----|-------|
| Kararı gerekçesiyle yaz | Teknolojiyi moda diye seçmek |
| Maliyet ve riski seçeneklerle sun | Tek çözümü dayatmak |
| Kararı ölçütle yeniden değerlendir | Kararı bir daha gözden geçirmemek |

**Kontrol listesi**

- [ ] Her büyük kararın karar kaydı var
- [ ] 'Yapmama' seçeneğini değerlendirdim
- [ ] Ekip kararı anlayıp anlatabiliyor

## Görselle ilgili notlar

- **Yol tek değil.** Teknik liderlik yapmadan uzman (staff veya principal) kulvarında ilerlemek de mümkün.
- **CQRS, MediatR ve mikroservis hedef değil, seçenektir.** İhtiyaç yoksa karmaşıklık ekler. MediatR'ın yeni sürümleri ticari lisanslıdır; kullanmadan önce lisansa bak.
- **AI mimarlığı diğerlerinin yerine geçmez;** sistem tasarımı, güvenlik ve maliyet bilgisi üzerine eklenir.

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| MediatR | 2014 | D | ⚠️ eski veya değişti | Lisans anahtarı isteyen ticari modele geçti; düz handler sınıfı yeterli olabilir |
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |

**Bugün için best practice:** MediatR eklemeden önce lisansı ve gerçekten gerekip gerekmediğini değerlendir.

## Kaynaklar

Açıklamalar genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7472838138453745664/)
