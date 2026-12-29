// Üretim: zaman aşımı, yeniden deneme, yedek model, maliyet ve iz kaydı. Model çağrıları sahtedir.
// dotnet run 06_resilience.cs
using System.Diagnostics;

var attempts = 0;
Task<Reply> Primary(string q, CancellationToken ct) =>       // ilk iki çağrıda hata verir
    ++attempts <= 2 ? throw new HttpRequestException("503") : Task.FromResult(new Reply("birincil cevap", 800, 200));
Task<Reply> Broken(string q, CancellationToken ct) => throw new HttpRequestException("503");
async Task<Reply> Slow(string q, CancellationToken ct) { await Task.Delay(5000, ct); return new("geç", 0, 0); }
Task<Reply> Backup(string q, CancellationToken ct) => Task.FromResult(new Reply("yedek cevap", 800, 150));

// TL / 1000 token; fiyatlar uydurulmuştur
var price = new Dictionary<string, (decimal In, decimal Out)> { ["primary"] = (0.10m, 0.40m), ["backup"] = (0.02m, 0.08m) };

async Task<string> Ask(string name, Func<string, CancellationToken, Task<Reply>> model)
{
    var trace = Guid.NewGuid().ToString("N")[..8];
    var chain = new[] { (Id: "primary", Call: model, Tries: 3), (Id: "backup", Call: Backup, Tries: 1) };
    foreach (var (id, call, tries) in chain)
        for (var i = 1; i <= tries; i++)
        {
            var watch = Stopwatch.StartNew();
            using var cts = new CancellationTokenSource(TimeSpan.FromMilliseconds(200));
            try
            {
                var r = await call(name, cts.Token);
                var cost = (r.In * price[id].In + r.Out * price[id].Out) / 1000;
                Console.WriteLine($"  trace={trace} model={id} try={i} ok maliyet={cost:0.000} TL");
                return r.Text;
            }
            catch (Exception e) when (e is HttpRequestException or OperationCanceledException)
            {
                var reason = e is OperationCanceledException ? "zaman aşımı" : e.Message;
                Console.WriteLine($"  trace={trace} model={id} try={i} hata={reason} {watch.ElapsedMilliseconds / 100 * 100}ms");
                await Task.Delay(50 * i);          // artan bekleme
            }
        }
    return "Şu an yanıt veremiyorum; talebinizi bir temsilciye ilettim.";
}

Console.WriteLine($"Geçici hata  -> {await Ask("soru 1", Primary)}");
Console.WriteLine($"Kalıcı hata  -> {await Ask("soru 2", Broken)}");
Console.WriteLine($"Yavaş model  -> {await Ask("soru 3", Slow)}");

record Reply(string Text, int In, int Out);
