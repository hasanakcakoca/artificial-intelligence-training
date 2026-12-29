// Python'da eğitilen modeli C# ile çalıştırır, sonra yerel dil modeline soru sorar.
using System.Globalization;
using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;

var artifacts = args.Length > 0 ? args[0] : "projects/goruntu-tanima/artifacts";
string[] classes =
[
    "tişört", "pantolon", "kazak", "elbise", "mont",
    "sandalet", "gömlek", "spor ayakkabı", "çanta", "bot",
];
Console.OutputEncoding = System.Text.Encoding.UTF8;

// 1) ONNX ile çıkarım. Oturum (session) pahalıdır: bir kez oluştur, tekrar kullan.
using var session = new InferenceSession(Path.Combine(artifacts, "cnn.onnx"));

var bytes = File.ReadAllBytes(Path.Combine(artifacts, "sample.bin"));
var pixels = new float[bytes.Length / sizeof(float)];
Buffer.BlockCopy(bytes, 0, pixels, 0, bytes.Length);
var image = new DenseTensor<float>(pixels, [1, 1, 28, 28]); // adet, kanal, yükseklik, genişlik

using var results = session.Run([NamedOnnxValue.CreateFromTensor("image", image)]);
var logits = results[0].AsEnumerable<float>().ToArray();
var best = Array.IndexOf(logits, logits.Max());

var expected = File.ReadAllText(Path.Combine(artifacts, "expected.txt"))
    .Split(' ')
    .Select(v => float.Parse(v, CultureInfo.InvariantCulture))
    .ToArray();
var difference = logits.Zip(expected, (a, b) => Math.Abs(a - b)).Max();
Console.WriteLine($"C# tahmini: {classes[best]}  (Python ile en büyük fark: {difference:F4})");

// 2) Yerel dil modeli: Ollama'nın HTTP API'si.
var model = Environment.GetEnvironmentVariable("CHAT_MODEL") ?? "qwen3:8b";
using var http = new HttpClient { Timeout = TimeSpan.FromMinutes(5) };
var response = await http.PostAsJsonAsync("http://127.0.0.1:11434/api/chat", new
{
    model,
    stream = false,
    think = false,
    messages = new[] { new { role = "user", content = "ONNX nedir? Tek cümleyle Türkçe anlat." } },
});
response.EnsureSuccessStatusCode();
var json = await response.Content.ReadFromJsonAsync<JsonElement>();
Console.WriteLine(json.GetProperty("message").GetProperty("content").GetString());
