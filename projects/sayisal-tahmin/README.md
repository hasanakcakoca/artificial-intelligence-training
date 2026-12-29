# Sayısal tahmin: satış ve anomali

**Gerçek iş:** stok/personel planlamak için günlük satış tahmini, olağandışı günleri yakalamak.

```bash
uv run python -m sayisal_tahmin.train
uv run python -m sayisal_tahmin.evaluate
uv run python -m sayisal_tahmin.predict
```

## Nasıl çalışır

Özellikler yalnızca gelecekte de bilinen şeylerdir: trend, haftanın günü, yılın zamanı, planlanan kampanya. Model satışın logaritmasını doğrusal olarak tahmin eder (Huber kaybı: aykırı günlerden az etkilenir).

Değerlendirme **geçmişe dönük testtir**: model her seferinde yalnızca geçmişi görür. Zaman serisinde rastgele bölme yapma.

## Sonuçlar

Ortalama yüzde hata (MAPE), 6 × 28 günlük geçmişe dönük test:

| Model | MAPE |
|-------|------|
| Temel (geçen haftayı tekrarla) | %12.0 |
| Gradient boosting | %10.0 |
| Doğrusal (Huber) | %4.7 |

Anomali: eklenen 15 günün 15'i bulundu, 3 yanlış alarm (kesinlik %83, duyarlılık %100).

Buradan çıkan ders: karmaşık model her zaman iyi değildir. Ağaç tabanlı modeller görmedikleri büyüklükteki trendi uzatamaz. Veri sentetik ve doğrusal modelin varsayımlarına uygun üretildiği için fark gerçek veride daha küçük olabilir.

## Kendi verinle

`data/sales.csv`: `date,sales,campaign` sütunları (günde bir satır). `anomaly` sütunu yalnızca ölçüm içindir, zorunlu değil. En az bir yıllık veri gerekir. Bayram gibi özel günler için `features.py` içine sütun ekle.

## Alıştırma

`forecast(14, campaign_days=[5, 6])` ile kampanyanın etkisini karşılaştır.
