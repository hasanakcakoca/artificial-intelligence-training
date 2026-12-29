# 6. Üretimde AI

[Dizin](README.md) · Önceki: [Ajanlar](05-ajanlar.md) · Sonraki: [MLOps](07-mlops.md)

Hedef: güvenilir, güvenli ve maliyeti kontrol altında sistem.

## Konular

| Konu | Ne yapılır | Örnek ölçü veya kural |
|------|------------|-----------------------|
| Gözlemlenebilirlik (log, iz, metrik) | Her istekte iz kimliği, model, araç, token, süre | p95 gecikme, hata oranı |
| Değerlendirme ve test | Her prompt veya model değişiminde eval | Geçme eşiği altında yayın yok |
| Güvenlik ve veri gizliliği | En az yetki, maskeleme, saklama süresi | Kişisel veri loga açık yazılmaz |
| Maliyet | Küçük modele yönlendirme, önbellek, token sınırı | Çözülen talep başına maliyet |
| İnsan geri bildirimi | Beğeni, düzeltme, inceleme kuyruğu | Kötü örnekler eval setine eklenir |
| Yedek plan ve güvenilirlik | Zaman aşımı, yeniden deneme, yedek model, insana devir | Kullanıcı boş ekran görmez |

## Güvenlik: başlıca riskler

| Risk | Koruma |
|------|--------|
| Prompt injection | Dar araç yetkisi, riskli işte onay; filtre tek başına yetmez |
| Veri sızıntısı | Yetki filtresi, maskeleme |
| Aşırı yetkili ajan | Salt okuma varsayılan |
| Kontrolsüz maliyet | Hız, adım ve token sınırı |
| Çıktıyı güvenli sanmak | Model çıktısını SQL, HTML veya komut olarak doğrulamadan çalıştırma |

Ayrıntı: [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/)

## Örnek

[examples/06_resilience.cs](examples/06_resilience.cs): sahte modellerle üç durum (fiyatlar uydurma).

| Durum | Ne oldu |
|-------|---------|
| Geçici 503 | 3. denemede birincil model cevapladı |
| Kalıcı 503 | 3 deneme, sonra yedek model |
| Yavaş model | 200 ms zaman aşımı, sonra yedek model |

Her satırda iz kimliği, model, deneme ve maliyet yazılır.

**Gerçek sistemde:** .NET için `Microsoft.Extensions.Resilience` (Polly tabanlı) ve izleme için OpenTelemetry kullan; bu döngüyü elle yazma. Yalnız **tekrar etmesi güvenli** çağrıları yeniden dene; para hareketinde idempotency anahtarı gerekir. Yeniden denemeler toplam gecikmeyi büyütür, üst süre sınırı koy.

## Alıştırma

1. Yedek de hata verirse ne olduğunu dene.
2. İstek başına maliyet üst sınırı ekle.
