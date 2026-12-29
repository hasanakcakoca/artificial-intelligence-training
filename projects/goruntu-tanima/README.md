# Görüntü tanıma

**Gerçek iş:** ürün fotoğrafını kategorilemek, faturadan bilgi okumak.

| Komut | Ne yapar |
|-------|----------|
| `uv run python -m goruntu_tanima.train` | Doğrusal model ve CNN eğitir (Fashion-MNIST) |
| `uv run python -m goruntu_tanima.evaluate` | Hangi sınıflar karışıyor |
| `uv run python -m goruntu_tanima.predict resim.png` | Tek resim sınıflandırır |
| `uv run python -m goruntu_tanima.transfer [klasör]` | Hazır modeli kendi sınıflarına uyarlar |
| `uv run python -m goruntu_tanima.export_onnx` | Modeli [C# ve Rust](../../docs/04-csharp-ve-rust/01-hangi-dil.md) için ONNX'e aktarır |
| `uv run python -m goruntu_tanima.invoice [resim]` | Faturadan JSON çıkarır (`qwen2.5vl:7b`) |

## Üç yaklaşım

1. **Sıfırdan CNN:** bol ve etiketli veri varsa.
2. **Transfer learning:** az veri varsa (sınıf başına onlarca resim). Gerçek işlerde ilk tercih.
3. **Görsel dil modeli:** hiç eğitmeden, talimatla. Fatura/belge okuma için uygun.

## Sonuçlar

| Deney | Sonuç |
|-------|-------|
| Doğrusal model (Fashion-MNIST test) | %84.0 |
| CNN (Fashion-MNIST test) | %91.7 |
| Transfer learning, 3 şekil (24 test resmi) | %100 |
| Sentetik fatura | 4 alanın 4'ü doğru |

En zor sınıf gömlek (%73.2). Fatura denemesinde ilk sürüm toplam yerine **ara toplamı** döndürdü; bu yüzden artık ara toplam, KDV ve genel toplam ayrı istenir ve `consistent` alanı tutarlılığı kodla denetler. Tek bir örnek faturayla ölçüldü.

Sınırlar: CNN yalnızca Fashion-MNIST'e benzeyen görüntülerde (düz zeminde tek giysi, ortada) anlamlıdır; rastgele bir telefon fotoğrafında yanılır. Transfer örneğindeki şekiller çok kolaydır. Fatura okumada model rakam uydurabilir: tutarları doğrulamadan muhasebeye işleme.

## Kendi verinle

`transfer` için klasör düzeni: `klasör/<sınıf adı>/*.jpg`. Kaydedilen `artifacts/transfer.pt` yalnızca son katmanı içerir ve web uygulamasına bağlı değildir.
