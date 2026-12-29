# Best Practice: .NET ile AI Uygulaması

[Dizin](README.md)

Bunlar öneridir; bağlamına göre uyarla.

## 10 temel ilke

1. **En basit çözümle başla:** kod, sonra tek model çağrısı, sonra RAG, sonra iş akışı, en son ajan.
2. **Eval önce gelir.** İlk sürümden önce gerçek sorulardan bir test listesi.
3. **Kural kodda, dil modelde.** Yetki, tutar sınırı, süre hesabı modele bırakılmaz.
4. **Model çıktısına güvenme;** şemayla doğrula, çalıştırmadan denetle.
5. **İşlem durumunu kod bildirsin,** model değil.
6. **En az yetki;** riskli işlemde insan onayı.
7. **Her çağrıyı izle:** iz kimliği, model, token, süre, maliyet.
8. **Her dış çağrıya zaman aşımı ve yedek plan.**
9. **Sürümle:** kod, prompt, model, belge, indeks.
10. **Sağlayıcıyı soyutla** (`IChatClient`), ama gereğinden fazla katman kurma.

## Kontrol listeleri

### Arka uç
- [ ] Her uçta yetki ve kayıt sahipliği kontrolü
- [ ] `CancellationToken` sonuna kadar taşınıyor
- [ ] Yazma işlemleri idempotent
- [ ] Sırlar kodda ve depoda değil

### Mimari
- [ ] İş kuralı tek yerde; web ve ajan aynı komutu kullanıyor
- [ ] Modüler monolit yetmeyene kadar servis bölünmedi
- [ ] Önemli kararların [karar kaydı](../2026-06-developer-to-ai-architect/README.md) var

### RAG
- [ ] Üst veride kaynak, sürüm, yetki
- [ ] Eski sürüm aramaya girmiyor
- [ ] Arama ve cevap ayrı ölçülüyor
- [ ] "Bilmiyorum" durumu test ediliyor
- [ ] Cevapta kaynak gösteriliyor

### Ajan
- [ ] Araçlar dar ve amaca özel
- [ ] Kullanıcı kimliği oturumdan
- [ ] Adım, süre, maliyet sınırı
- [ ] Geri alınamaz işlemde onay
- [ ] "Araç sonucunda olmayan vaat" eval'de kontrol ediliyor

### Üretim
- [ ] Zaman aşımı, sınırlı yeniden deneme, yedek
- [ ] Kişisel veri loglarda maskeli
- [ ] Maliyet uyarısı tanımlı
- [ ] Kötü cevaplar eval setine geri dönüyor
- [ ] Geri dönüş (rollback) denenmiş

## Kaçınılacaklar

| Yapma | Yerine |
|-------|--------|
| Her işe ajan | Akış veya düz kod |
| İlk günden mikroservis ve Kubernetes | Modüler monolit ve Compose |
| Ölçmeden re-ranking, çok ajan, fine-tuning | Önce taban ölçüm |
| `run_sql` gibi genel araç | Amaca özel araç |
| "Güvenli ol" talimatına güvenmek | Kodla zorlanan kural |
| Demo başarısını kalite sanmak | Eval ve gerçek kullanım |

## Yayın öncesi tek soru

> Model tamamen yanlış cevap verse veya yanlış aracı çağırsa **en kötü ne olur** ve bunu ne durdurur?

Cevabın "prompt'a yazdık" ise sistem henüz hazır değil.
