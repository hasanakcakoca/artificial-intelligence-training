// Sepete göre öneri. Kullanım: dotnet run --project <klasör> -- "çadır" "termos"
using System.Text.Json;

Console.OutputEncoding = System.Text.Encoding.UTF8;
const string Folder = "workspaces/examples/003-urun-onerisi/model";
using var model = new RecommenderModel(Folder);

// Sözleşme testi: Python ile aynı ürünler, aynı puanlar mı?
var json = File.ReadAllText(Path.Combine(Folder, "test_cases.json"));
var cases = JsonSerializer.Deserialize<List<TestCase>>(json, JsonSerializerOptions.Web)!;
foreach (var c in cases)
{
    var (items, scores) = model.Recommend(c.Basket);
    var close = scores.Zip(c.Scores, (a, b) => Math.Abs(a - b)).All(d => d <= 1e-4f);
    if (!items.SequenceEqual(c.Items) || !close)
    {
        Console.WriteLine($"UYUŞMAZLIK: sepet [{string.Join(", ", c.Basket)}]");
        return 1;
    }
}
Console.WriteLine($"{cases.Count} test sepeti Python ile aynı");

string[] names = args.Length > 0 ? args : ["çadır", "termos"];
var basket = new List<long>();
foreach (var name in names)
{
    var id = Array.IndexOf(model.Catalog.Products, name);
    if (id <= 0)
    {
        Console.WriteLine($"Katalogda yok: {name}");
        return 1;
    }
    basket.Add(id);
}

var (recommended, probabilities) = model.Recommend(basket);
Console.WriteLine($"Sepet: {string.Join(", ", names)}");
foreach (var (item, score) in recommended.Zip(probabilities))
{
    Console.WriteLine($"  öneri: {model.Catalog.Products[item],-18} {score:P0}");
}
return 0;

record TestCase(long[] Basket, long[] Items, float[] Scores);
