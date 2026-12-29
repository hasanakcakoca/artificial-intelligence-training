# Örnekler

Her örnek uçtan uca bir hikâyedir: **Python'da eğit → ONNX'e çevir → C# ve Rust'ta kullan.**

## Klasör düzeni

```
NNN-kisa-ad/            001, 002 … öğrenme sırası
├─ README.md            ders: problem, adımlar, sonuç, alıştırma
├─ python/              data.py (veri), train.py (eğit + ölç + çevir)
├─ model/               üretilen model.onnx + test_cases.json (git dışında)
├─ csharp/              .NET uygulaması
└─ rust/                Rust programı
```

## Kurallar

1. Örnekler birbirinden bağımsızdır; biri diğerinin kodunu içe aktarmaz.
2. **Ön işleme mümkünse modelin içine** konur; diller arasında fark oluşmaz.
3. `test_cases.json` sözleşmedir: C# ve Rust, Python ile aynı sonucu vermiyorsa hata verir.
4. Her model önce basit bir yöntemle karşılaştırılır.
5. Komutlar depo kökünden çalıştırılır. Python ortamı ortaktır (`uv sync`).

## Liste

| # | Örnek | Öğrettiği | Durum |
|---|-------|-----------|-------|
| 001 | [İade riski tahmini](001-iade-riski/README.md) | Sayısal girdi, eğit/çevir/kullan döngüsü | Hazır |
| 002 | [Ürün başlığından kategori](002-urun-kategorisi/README.md) | Metin: diller arası aynı ön işleme | Hazır |
| 003 | ["Bunu alan şunu da aldı" öneri](003-urun-onerisi/README.md) | Embedding ve benzerlik | Hazır |
| 004 | Ürün fotoğrafı sınıflandırma | Görüntü, transfer learning | Planlanan |
