using System.Text.Json;
using System.Text.Json.Serialization;
using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;

public record Vocabulary(
    string[] Labels,
    [property: JsonPropertyName("max_length")] int MaxLength,
    Dictionary<string, long> Vocab);

/// <summary>Sözlük + ONNX modeli. Web uygulamasında tek örnek (singleton) olarak kullan.</summary>
public sealed class CategoryModel : IDisposable
{
    private readonly InferenceSession _session;
    private readonly Vocabulary _vocabulary;

    public CategoryModel(string folder)
    {
        _session = new InferenceSession(Path.Combine(folder, "category.onnx"));
        var json = File.ReadAllText(Path.Combine(folder, "vocab.json"));
        _vocabulary = JsonSerializer.Deserialize<Vocabulary>(json, JsonSerializerOptions.Web)!;
    }

    public long[] Encode(string title) =>
        Tokenizer.Encode(title, _vocabulary.Vocab, _vocabulary.MaxLength);

    public float[] Probabilities(string title)
    {
        var input = new DenseTensor<long>(Encode(title), [1, _vocabulary.MaxLength]);
        using var results = _session.Run([NamedOnnxValue.CreateFromTensor("ids", input)]);
        return results[0].AsEnumerable<float>().ToArray();
    }

    public (string Label, float Confidence) Predict(string title)
    {
        var scores = Probabilities(title);
        var best = Array.IndexOf(scores, scores.Max());
        return (_vocabulary.Labels[best], scores[best]);
    }

    public void Dispose() => _session.Dispose();
}
