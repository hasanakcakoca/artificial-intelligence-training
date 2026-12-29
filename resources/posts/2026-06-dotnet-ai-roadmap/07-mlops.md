# 7. MLOps

[Dizin](README.md) · Önceki: [Üretim](06-uretim.md) · Ayrıca: [Best practice](best-practices.md)

Modeli yayınla, izle, iyileştir; bu döngü sürekli.

```mermaid
flowchart LR
  D[Veri hattı] --> F[Özellikler] --> T[Eğitim] --> R[(Model kaydı)] --> C[CI/CD kapısı] --> P[Üretim] --> M[İzleme ve drift] --> D
```

## Konular

| Konu | Tek cümle | Küçük başlangıç |
|------|-----------|-----------------|
| Veri hatları | Veriyi tekrarlanabilir biçimde hazırlama | Sürümlenmiş bir betik |
| Feature store | Eğitim ve canlıda aynı özellikler | Ortak bir özellik fonksiyonu |
| Model eğitimi ve fine-tuning | Modeli kendi verinle eğitme | [Fine-tuning](../../../docs/02-dil-modelleri/05-fine-tuning.md) |
| Model kaydı | Sürüm, ölçüm, veri bilgisi | Sürüm numaralı dosya ve JSON |
| ML için CI/CD | Test ve eşik geçmeden yayın yok | Pipeline'da eval adımı |
| İzleme ve drift | Girdi veya başarı değişimini yakalama | Haftalık dağılım kontrolü |

## Hazır LLM kullanıyorsan

| Klasik ML | LLM uygulaması karşılığı |
|-----------|--------------------------|
| Model sürümü | Model adı ve sürümü, prompt sürümü |
| Eğitim verisi sürümü | Belge ve indeks sürümü |
| F1 eşiği | Eval geçme oranı |
| Veri drift'i | Soru türlerinin değişmesi |

Feature store ve eğitim hattı çoğunlukla gerekmez.

## Örnek

[examples/07_mlops.py](examples/07_mlops.py):

```text
benzer hafta       PSI=0.040  normal
kampanya haftası   PSI=2.058  UYARI: incele
model 1.1 (f1=0.842): reddedildi
model 1.2 (f1=0.87): yayında
üretimde: 1.2 | geri dönüş için: 1.0
```

- **PSI** iki dağılımın farkını ölçer. 0.2 yaygın bir başparmak kuralıdır, kesin sınır değildir.
- Drift "model bozuldu" demek değildir; incele demektir. Kampanya haftası beklenen bir değişim olabilir.
- 1.1 eşiği geçti ama kazanç çok küçük olduğu için reddedildi.

**Depoda:** [iade riski](../../../workspaces/examples/001-iade-riski/README.md) Python'da eğitip ONNX ile C#'ta kullanır.

## Alıştırma

1. `promote` sonrası geri dönüş (`rollback`) fonksiyonu yaz.
2. Kayda eğitim verisinin özetini (hash) ekle.
