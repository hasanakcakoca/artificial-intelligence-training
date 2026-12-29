using System.Text.Json;
using System.Text.Json.Serialization;
using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;

public record Catalog(string[] Products, [property: JsonPropertyName("max_basket")] int MaxBasket);

/// <summary>Katalog + ONNX modeli. Web uygulamasında tek örnek (singleton) olarak kullan.</summary>
public sealed class RecommenderModel : IDisposable
{
    private readonly InferenceSession _session;

    public Catalog Catalog { get; }

    public RecommenderModel(string folder)
    {
        _session = new InferenceSession(Path.Combine(folder, "recommender.onnx"));
        var json = File.ReadAllText(Path.Combine(folder, "catalog.json"));
        Catalog = JsonSerializer.Deserialize<Catalog>(json, JsonSerializerOptions.Web)!;
    }

    public (long[] Items, float[] Scores) Recommend(IEnumerable<long> basket)
    {
        var ids = new long[Catalog.MaxBasket]; // 0 = boş yer
        var i = 0;
        foreach (var id in basket.Take(ids.Length)) ids[i++] = id;

        var input = new DenseTensor<long>(ids, [1, ids.Length]);
        using var results = _session.Run([NamedOnnxValue.CreateFromTensor("basket", input)]);
        var items = results.First(r => r.Name == "items").AsEnumerable<long>().ToArray();
        var scores = results.First(r => r.Name == "scores").AsEnumerable<float>().ToArray();
        return (items, scores);
    }

    public void Dispose() => _session.Dispose();
}
