# C# ve Rust: hangi dil, ne için?

## Öneri

**Modeli Python'da eğit, üretimde gereken yerde C# veya Rust ile çalıştır.** Eğitim tarafındaki kütüphaneler, örnekler ve hazır modeller ağırlıkla Python'dadır. Bir modeli *kullanmak* için dil değiştirmen gerekmez.

```mermaid
flowchart LR
  P[Python: veri + eğitim] --> O[[model.onnx]]
  O --> C[C#: .NET uygulaması]
  O --> R[Rust: hızlı, küçük servis veya cihaz]
```

**ONNX**, eğitilmiş modeli dilden bağımsız saklayan dosya biçimidir.

| Durumun                                                | Seçim                                          |
| ------------------------------------------------------ | ---------------------------------------------- |
| Yeni öğreniyorsun                                      | Python ([yol haritası](../00-yol-haritasi.md)) |
| Ürünün .NET üzerinde                                   | **C#**                                         |
| Düşük bellek, tek çalıştırılabilir dosya, gömülü cihaz | **Rust**                                       |
| Web uygulaman zaten MERN + Python servisi              | Olduğu gibi bırak                              |

İkisinden birini seçeceksen **önce C#**: kütüphaneleri daha oturmuş, ONNX Runtime'ı Microsoft doğrudan destekliyor. Rust'ı somut bir ihtiyacın olduğunda ekle.

## Hız hakkında

Model hesabının çoğu zaten C++/CUDA çekirdeklerinde yapılır; dili değiştirmek modeli kendiliğinden hızlandırmaz. Kazanç daha çok başlangıç süresi, bellek, dağıtım kolaylığı ve ön/son işlemededir. Karar vermeden kendi yükünde ölç.

## En sık hata: ön işleme farkı

Model, eğitimde gördüğü biçimde girdi ister (boyut, renk, ölçek, normalizasyon). Python'daki ön işlemeyi diğer dilde yeniden yazarken küçük bir fark, hata vermeden yanlış sonuç üretir. Çare: Python'dan örnek girdi ve beklenen çıktıyı kaydet, diğer dilde karşılaştır. Bu depodaki örnekler bunu yapar.

```bash
uv run python -m goruntu_tanima.export_onnx    # cnn.onnx + sample.bin + expected.txt
```

Önce `uv run python -m goruntu_tanima.train` çalışmış olmalı. Sonra: [C#](02-csharp.md), [Rust](03-rust.md).

## Alıştırma

Kendi işinden bir senaryo seç ve yukarıdaki tabloya göre dil kararını tek cümleyle gerekçelendir.
