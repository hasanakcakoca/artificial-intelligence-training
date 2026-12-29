# 001: İade riski tahmini

**E-ticaret sorusu:** Bu sipariş iade edilir mi? Risk yüksekse sipariş sırasında beden rehberi göstermek gibi bir önlem alınabilir.

```mermaid
flowchart LR
  A[python/data.py<br/>sipariş verisi] --> B[python/train.py<br/>eğit + ölç] --> C[[model/return_risk.onnx]]
  C --> D[csharp<br/>.NET uygulaması]
  C --> E[rust<br/>küçük, hızlı program]
```

## Çalıştır (depo kökünden)

```bash
uv run python workspaces/examples/001-iade-riski/python/train.py
dotnet run --project workspaces/examples/001-iade-riski/csharp
cargo run --release --manifest-path workspaces/examples/001-iade-riski/rust/Cargo.toml
```

İlk komut modeli üretir; diğer ikisi ona ihtiyaç duyar.

## 1. Veri ve eğitim

Her sipariş 5 sayı ve 1 cevaptır:

| Girdi (bu sırayla) | Anlamı |
|--------------------|--------|
| `price_tl` | Fiyat |
| `discount_rate` | İndirim oranı |
| `delivery_days` | Teslimat günü |
| `past_return_rate` | Müşterinin geçmiş iade oranı |
| `is_sized` | Beden/numara seçiliyor mu |

**Cevap:** iade edildi mi (0 / 1).

Model tahmin yapar, gerçek cevapla karşılaştırır (kayıp), ağırlıklarını düzeltir. `train.py` bunu 10 tur tekrarlar. Verinin %80'i öğrenmeye, %20'si sınamaya ayrılır.

## 2. ONNX'e çevirme

`export` fonksiyonu modeli tek dosyaya yazar. Ölçekleme ve sigmoid modelin içinde olduğu için C# ve Rust **ham sayıları** verip doğrudan olasılık alır.

## 3. Kullanma

| | C# | Rust |
|--|----|------|
| Model katmanı | [RiskModel.cs](csharp/RiskModel.cs) | [model.rs](rust/src/model.rs) |
| Program | [Program.cs](csharp/Program.cs) | [main.rs](rust/src/main.rs) |

Model katmanı ayrı dosyada: web API yazarken yalnızca onu taşırsın.

## Sonuçlar

| Yöntem | Doğruluk | AUC |
|--------|----------|-----|
| Temel (hiç iade olmaz de) | %48.7 | 0.500 |
| Lojistik regresyon | %68.8 | 0.759 |
| Sinir ağı | %69.2 | 0.759 |

C# ve Rust, 20 test örneğinde Python ile aynı sonucu verdi.

**Ne öğrendik?**

- Sinir ağı basit yöntemden neredeyse farksız. Gerçek projede **lojistik regresyonu seçerdin**: daha basit ve açıklanabilir.
- Doğruluk %100 olamaz: iadede şans payı var, bu bilgi 5 sayının içinde yok.
- AUC: rastgele bir iade edilen ve edilmeyen siparişten, iade edilene daha yüksek skor verme olasılığı. 0.5 yazı tura, 1 kusursuz.

## Kendi mağazanda kullanmadan önce

- Veri sentetiktir ve kuralını biz yazdık; bu sayılar gerçek başarıyı göstermez.
- `past_return_rate` sipariş **anındaki** geçmişten hesaplanmalı; sonraki iadeleri katarsan [veri sızıntısı](../../../docs/01-temeller/04-overfitting.md) olur.
- Skoru müşteriyi engellemek için değil, yardımcı olmak için kullan. 0.5 eşiğini hata maliyetine göre seç.
- Kişiye ait geçmiş veriyi işlemek KVKK yükümlülüğü doğurur.

## Alıştırma

1. `data.py` içinde `sized` katsayısını `1.3` yerine `0` yap, yeniden eğit. Ayakkabı örneğinin riski nasıl değişti?
2. `Program.cs` içine kendi siparişini ekle.
3. Yeni bir özellik ekle (ör. `is_gift`). `data.py`, `FEATURES`, C# `Order` ve Rust `FEATURE_COUNT` birlikte değişmeli; birini unutursan ne olur?
