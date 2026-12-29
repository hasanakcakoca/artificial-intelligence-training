# 002: Ürün başlığından kategori

**E-ticaret sorusu:** Satıcının yazdığı "VOLT BLUETOOTH KULAKLIK" hangi kategoriye girmeli?

[001](../001-iade-riski/README.md)'den farkı: girdi **metin**. Model sayı ister; metni sayıya çeviren adımlar modelin dışında kalır ve **her dilde yeniden yazılır**.

```mermaid
flowchart LR
  A[başlık] --> B[normalize] --> C[3 harflik parçalar] --> D[sözlük: parça → sayı] --> E[[category.onnx]] --> F[kategori + güven]
```

## Çalıştır (depo kökünden)

```bash
uv run python workspaces/examples/002-urun-kategorisi/python/train.py
dotnet run --project workspaces/examples/002-urun-kategorisi/csharp -- "Nova siyah kazak"
cargo run --release --manifest-path workspaces/examples/002-urun-kategorisi/rust/Cargo.toml -- "Nova siyah kazak"
```

## Ön işleme

`"Kazak!"` → `kazak` → ` ka`, `kaz`, `aza`, `zak`, `ak ` → sözlükteki numaralar → 64 uzunluğa 0 ile tamamla.

| Python | C# | Rust |
|--------|----|------|
| [tokenizer.py](python/tokenizer.py) | [Tokenizer.cs](csharp/Tokenizer.cs) | [tokenizer.rs](rust/src/tokenizer.rs) |

### Sessiz hata tuzakları

- **Türkçe I/İ:** varsayılan küçültme `I` → `i` yapar, Türkçede `ı` olmalı. Üç dilde de önce elle değiştiriyoruz.
- **Rust'ta bayt ve karakter:** `ş` 2 bayttır; metni karakter listesine çevirmeden kesersen program çöker veya yanlış parça üretir.
- **"Harf" tanımı dile göre değişir:** `isalnum` yerine izinli karakter listesini açıkça yazdık.

`test_cases.json` hem sayıları hem olasılıkları karşılaştırır; 26 örneğin içinde büyük İ, emoji, sekme ve boş başlık var.

## Sonuçlar

| Test | Doğruluk |
|------|----------|
| Eğitimde görülen ürün türleri, yeni başlıklar | %100 |
| Eğitimde **hiç görülmeyen** ürün türleri | %34.2 |

5 kategoride rastgele tahmin %20'dir.

**Ne öğrendik?**

- %100 etkileyici değil: başlıklar sentetik ve ürün adı kategoriyi ele veriyor.
- Model ürünü "anlamıyor", gördüğü harf parçalarını tanıyor.
- **Güven skoru yanıltabilir.** Görülmemiş ürünlerde %80 üstü güvenle verilen cevapların yalnızca %58.6'sı doğru. "Ahşap satranç takımı" hiçbir kategoriye tam uymadığı halde %100 `ev-mutfak` çıkıyor ("takımı" nevresim takımından tanıdık). Yani `güven >= 0.8` kuralı tek başına seni **korumaz**.

Çareler: her ürün türünden gerçek örnek toplamak, bir `diğer` kategorisi eklemek veya anlam yakalayan hazır embedding modeli kullanmak ([embedding](../../../docs/02-dil-modelleri/02-embedding.md)).

## Kendi kataloğunla

`data.py` içindeki `generate` fonksiyonunu `(başlık, kategori_numarası)` listeleri döndürecek şekilde değiştir, `PRODUCTS` yerine kendi kategori listeni kullan. Testi, eğitimde olmayan satıcı veya markalardan ayır.

## Alıştırma

1. `Tokenizer.cs` içindeki `İ`/`I` değiştirmesini sil ve çalıştır. Sözleşme testi ne diyor?
2. `HELD_OUT` değerini 0 yap; satranç örneği değişti mi?
3. `diğer` kategorisi için alakasız ürünler ekle.
