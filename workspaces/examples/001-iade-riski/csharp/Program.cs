// 3. adım (C#): eğitilmiş modeli .NET uygulamasında kullan.
using System.Text.Json;

Console.OutputEncoding = System.Text.Encoding.UTF8;
var folder = args.Length > 0 ? args[0] : "workspaces/examples/001-iade-riski/model";
using var model = new RiskModel(Path.Combine(folder, "return_risk.onnx"));

// Önce sözleşme testi: Python ile aynı sonucu veriyor muyuz?
var json = File.ReadAllText(Path.Combine(folder, "test_cases.json"));
var cases = JsonSerializer.Deserialize<List<TestCase>>(json, JsonSerializerOptions.Web)!;
var difference = cases.Max(c => Math.Abs(model.Predict(c.Features) - c.Risk));
Console.WriteLine($"{cases.Count} test örneği, Python ile en büyük fark: {difference:F6}");
if (difference > 1e-4f) return 1;

// Sonra iş kuralı: skor tek başına karar değildir.
(string Name, Order Order)[] orders =
[
    ("Kulaklık, hızlı teslimat", new Order(900, 0.05f, 2, 0.05f, false)),
    ("Ayakkabı, sık iade eden", new Order(1800, 0.50f, 9, 0.60f, true)),
];
foreach (var (name, order) in orders)
{
    var risk = model.Predict(order.ToFeatures());
    var action = risk >= 0.5f ? "beden rehberini göster" : "normal akış";
    Console.WriteLine($"{name,-28} iade riski {risk:P0} -> {action}");
}
return 0;

record TestCase(float[] Features, float Risk);
