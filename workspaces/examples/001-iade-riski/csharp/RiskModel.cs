using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;

/// <summary>Bir siparişin modele verilen bilgileri. Alan sırası Python'daki FEATURES ile aynı.</summary>
public record Order(float PriceTl, float DiscountRate, float DeliveryDays, float PastReturnRate, bool IsSized)
{
    public float[] ToFeatures() =>
        [PriceTl, DiscountRate, DeliveryDays, PastReturnRate, IsSized ? 1f : 0f];
}

/// <summary>ONNX modelini saran sınıf. Web uygulamasında tek örnek (singleton) olarak kullan.</summary>
public sealed class RiskModel(string path) : IDisposable
{
    private readonly InferenceSession _session = new(path);

    public float Predict(float[] features)
    {
        var input = new DenseTensor<float>(features, [1, features.Length]);
        using var results = _session.Run([NamedOnnxValue.CreateFromTensor("features", input)]);
        return results[0].AsEnumerable<float>().First();
    }

    public void Dispose() => _session.Dispose();
}
