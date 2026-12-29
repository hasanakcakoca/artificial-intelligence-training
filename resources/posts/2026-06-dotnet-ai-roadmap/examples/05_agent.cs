#:package Microsoft.Extensions.AI@11.*
#:package OllamaSharp@5.*
#:property PublishAot=false
// Ajan: iki araç, oturum yetkisi, tutar sınırı, adım sınırı. Ollama'da qwen3:8b gerekir.
// dotnet run 05_agent.cs
using System.ComponentModel;
using Microsoft.Extensions.AI;
using OllamaSharp;

const string CurrentUser = "ayse";                 // kimlik oturumdan gelir, modelden değil
var orders = new Dictionary<string, (string Owner, decimal Total)>
{
    ["A-1"] = ("ayse", 450m), ["A-2"] = ("ayse", 4500m), ["B-1"] = ("mehmet", 100m),
};
var refunded = new HashSet<string>();
var pendingApproval = new HashSet<string>();

string Refund(string id)
{
    if (!orders.TryGetValue(id, out var o) || o.Owner != CurrentUser) return "Sipariş bulunamadı";
    if (refunded.Contains(id)) return "Zaten iade edildi";
    if (o.Total > 1000m) { pendingApproval.Add(id); return "İnsan onayına gönderildi"; }
    refunded.Add(id);
    return "İade yapıldı";
}

var tools = new List<AITool>
{
    AIFunctionFactory.Create(
        ([Description("Sipariş numarası")] string id) =>
            orders.TryGetValue(id, out var o) && o.Owner == CurrentUser ? $"Tutar: {o.Total} TL" : "Sipariş bulunamadı",
        "get_order", "Siparişin tutarını döndürür."),
    AIFunctionFactory.Create(
        ([Description("Sipariş numarası")] string id) =>
        {
            var result = Refund(id);
            Console.WriteLine($"  [refund_order {id} -> {result}]");
            return result;
        },
        "refund_order", "Siparişin iadesini başlatır."),
};

IChatClient client = new ChatClientBuilder(new OllamaApiClient(new Uri("http://127.0.0.1:11434"), "qwen3:8b"))
    .UseFunctionInvocation(configure: f => f.MaximumIterationsPerRequest = 5)
    .Build();

const string System = "Destek asistanısın. İade için refund_order aracını kullan. " +
                      "Aracın döndürdüğü sonucu aynen bildir. Kısa ve Türkçe yaz.";

foreach (var id in new[] { "A-1", "A-2", "B-1" })
{
    Console.WriteLine($"\nKullanıcı: {id} siparişimi iade et.");
    var response = await client.GetResponseAsync(
        [new(ChatRole.System, System), new(ChatRole.User, $"{id} siparişimi iade et.")],
        new ChatOptions { Tools = tools });
    Console.WriteLine($"Ajan: {response.Text.Trim()}");
}

Console.WriteLine($"\niade edilen: [{string.Join(", ", refunded)}]  onay bekleyen: [{string.Join(", ", pendingApproval)}]");
