# Lab 01: Perceptron

Tek nöronlu bir yapay zeka. Kuralı yazmıyoruz; örneklerden kendisi buluyor. Teori: [Nöron ve sinir ağı](../../docs/01-temeller/02-noron-ve-sinir-agi.md).

```bash
uv run python labs/01-perceptron/perceptron.py
```

Çıktı:

```
AND (ikisi de 1)         beklenen=[0, 0, 0, 1] tahmin=[0, 0, 0, 1]  -> 6. turda öğrendi
OR  (en az biri 1)       beklenen=[0, 1, 1, 1] tahmin=[0, 1, 1, 1]  -> 4. turda öğrendi
XOR (yalnızca biri 1)    beklenen=[0, 1, 1, 0] tahmin=[1, 1, 0, 0]  -> ÖĞRENEMEDİ
```

**Neden XOR olmuyor?** Dört noktayı kâğıda çiz: 1'leri 0'lardan ayıran tek bir düz çizgi yok.

## Alıştırma

1. `train` içinde her turda `weights` ve `bias` yazdır; öğrenmeyi izle.
2. NAND kapısını ekle.
3. İş örneği: `[sipariş tutarı yüksek mi, yeni müşteri mi] -> elle kontrol edilsin mi` tablosu uydur ve öğret.
