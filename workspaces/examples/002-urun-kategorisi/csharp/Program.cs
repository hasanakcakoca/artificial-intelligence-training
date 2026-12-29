// Ürün başlığından kategori. Kullanım: dotnet run --project <klasör> -- "ürün başlığı"
using System.Text.Json;

Console.OutputEncoding = System.Text.Encoding.UTF8;
const string Folder = "workspaces/examples/002-urun-kategorisi/model";
using var model = new CategoryModel(Folder);

// Sözleşme testi: hem sayılar (ön işleme) hem olasılıklar (model) Python ile aynı mı?
var json = File.ReadAllText(Path.Combine(Folder, "test_cases.json"));
var cases = JsonSerializer.Deserialize<List<TestCase>>(json, JsonSerializerOptions.Web)!;
foreach (var c in cases)
{
    var sameIds = model.Encode(c.Title).SequenceEqual(c.Ids);
    var difference = model.Probabilities(c.Title).Zip(c.Probabilities, (a, b) => Math.Abs(a - b)).Max();
    if (!sameIds || difference > 1e-4f)
    {
        Console.WriteLine($"UYUŞMAZLIK: '{c.Title}' (sayılar aynı: {sameIds})");
        return 1;
    }
}
Console.WriteLine($"{cases.Count} test örneği Python ile aynı");

string[] titles = args.Length > 0
    ? args
    : ["Nova siyah kazak", "VOLT BLUETOOTH KULAKLIK", "Mira yüz kremi 2'li", "ahşap satranç takımı"];
foreach (var title in titles)
{
    var (label, confidence) = model.Predict(title);
    var action = confidence >= 0.8f ? "otomatik ata" : "insana sor";
    Console.WriteLine($"{title,-28} {label,-11} {confidence:P0} -> {action}");
}
return 0;

record TestCase(string Title, long[] Ids, float[] Probabilities);
