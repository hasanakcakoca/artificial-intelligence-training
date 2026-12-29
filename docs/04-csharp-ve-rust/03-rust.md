# Rust ile yapay zeka

Çalışan örnek: [main.rs](../../runtimes/rust/src/main.rs).

```mermaid
flowchart LR
  A[cnn.onnx] --> S[ort Session] --> R[sınıf]
  Q[soru] --> H[ureq] --> O[Ollama] --> C[cevap]
```

```bash
cargo run --release --manifest-path runtimes/rust/Cargo.toml    # depo kökünden
```

İlk derlemede paketler ve ONNX Runtime indirilir. Alınan çıktı (ilk satır): `Rust tahmini: bot  (Python ile en büyük fark: 0.0000)`.

## ONNX modeli çalıştırmak

```rust
let environment = ort::init().build()?;                         // süreç başına tek ortam
let mut session = Session::builder(&environment)?.commit_from_file("cnn.onnx")?;
let image = Tensor::from_array(([1usize, 1, 28, 28], pixels))?;
let outputs = session.run(ort::inputs!["image" => image])?;
let (_, logits) = outputs["logits"].try_extract_tensor::<f32>()?;
```

`ort` hâlâ **sürüm adayı** (2.0.0-rc.15) ve sürümler arasında API değişiyor; internette bulduğun `Session::builder()` örnekleri bu sürümde derlenmez. Bu yüzden [Cargo.toml](../../runtimes/rust/Cargo.toml) içinde sürüm sabitlendi.

`run` `&mut self` ister: bir oturumu iş parçacıkları arasında paylaşacaksan `Mutex` veya iş parçacığı başına oturum kullan.

## Kütüphane haritası

| İhtiyaç | Kütüphane (crate) | Bu depoda denendi mi |
|---------|-------------------|----------------------|
| ONNX modeli çalıştırmak | `ort` | Evet |
| Yerel dil modeli | `ureq` / `reqwest` ile Ollama | Evet (`ureq`) |
| Saf Rust ile model çalıştırma | `candle`, `tract` | Hayır |
| Rust içinde eğitim | `burn` | Hayır |
| Klasik ML | `linfa` | Hayır |

## Alıştırma

[Lab 01](../../labs/01-perceptron/README.md) perceptron'unu kütüphanesiz Rust ile yaz. AND ve OR öğrensin, XOR'da neden başarısız olduğunu göster.
