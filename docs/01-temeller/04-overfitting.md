# Overfitting (aşırı öğrenme, ezberleme)

Model eğitim verisini ezberler ama yeni veride başarısız olur. Sınav sorularını ezberleyen ama konuyu anlamayan öğrenci gibi.

```mermaid
flowchart LR
  D[Tüm veri] --> E[Eğitim: model öğrenir]
  D --> V[Doğrulama: ayarları seçersin]
  D --> T[Test: en sonda bir kez ölçersin]
```

## Nasıl anlaşılır?

| Eğitim skoru | Test skoru | Durum |
|--------------|------------|-------|
| Düşük | Düşük | Underfitting: model çok basit veya az eğitildi |
| Yüksek | Yüksek | İyi |
| Çok yüksek | Belirgin düşük | **Overfitting** |

## Çareler

Daha fazla ve çeşitli veri; daha küçük model; dropout ve weight decay; erken durdurma (early stopping).

## Veri sızıntısı (data leakage)

Test verisinden eğitime bilgi sızarsa skor sahte biçimde yükselir:

- Aynı müşterinin kayıtları hem eğitimde hem testte.
- Zaman serisinde geleceği görmek (rastgele bölmek yerine tarihe göre böl).
- Aynı cümle kalıbından üretilmiş örnekler iki tarafta. [Metin sınıflandırma](../../projects/metin-siniflandirma/README.md) projesi bu yüzden test kalıplarını ayrı tutar.

"%100 doğruluk" gördüğünde sevinme, sızıntı ara.

## Alıştırma

Metin sınıflandırma `data.py` dosyasında `TEST_TEMPLATES` ayrımını kaldırıp rastgele bölme yap, `data/` klasörünü sil, yeniden eğit. Skor nasıl değişti, neden yanıltıcı?
