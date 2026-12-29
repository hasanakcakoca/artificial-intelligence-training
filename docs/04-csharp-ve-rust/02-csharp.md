# C# ile yapay zeka

Çalışan örnek: [Program.cs](../../runtimes/csharp/Program.cs) (.NET 10).

```mermaid
flowchart LR
  A[cnn.onnx] --> S[InferenceSession] --> R[sınıf]
  Q[soru] --> H[HttpClient] --> O[Ollama] --> C[cevap]
```

```bash
dotnet run --project runtimes/csharp     # depo kökünden
```

Alınan çıktı (ilk satır): `C# tahmini: bot  (Python ile en büyük fark: 0,0000)`. İkinci kısım için Ollama açık olmalı.

## ONNX modeli çalıştırmak

```csharp
using var session = new InferenceSession("cnn.onnx");          // bir kez oluştur
var image = new DenseTensor<float>(pixels, [1, 1, 28, 28]);
using var results = session.Run([NamedOnnxValue.CreateFromTensor("image", image)]);
var logits = results[0].AsEnumerable<float>().ToArray();
```

Paket: `dotnet add package Microsoft.ML.OnnxRuntime`. `"image"` adı, Python'da aktarırken verilen `input_names` ile aynı olmalı.

ASP.NET Core'da `InferenceSession`'ı singleton olarak kaydet; her istekte oluşturma.

## Kütüphane haritası

| İhtiyaç | Kütüphane | Bu depoda denendi mi |
|---------|-----------|----------------------|
| Eğitilmiş modeli çalıştırmak | ONNX Runtime | Evet |
| Yerel dil modeli | Ollama HTTP API | Evet |
| Sağlayıcıdan bağımsız LLM arayüzü | Microsoft.Extensions.AI | Hayır |
| Araç kullanan ajanlar | Microsoft Agent Framework, Semantic Kernel | Hayır |
| .NET içinde klasik ML eğitimi | ML.NET | Hayır |
| .NET içinde derin öğrenme | TorchSharp | Hayır |

Ekran kartıyla çıkarım için ayrı ONNX Runtime paketleri ve ek ayar gerekir; bu örnek işlemcide (CPU) çalışır.

## Alıştırma

Örneği `POST /classify` uç noktası olan bir ASP.NET Core minimal API'ye dönüştür. 784 sayılık girdiyi doğrula.
