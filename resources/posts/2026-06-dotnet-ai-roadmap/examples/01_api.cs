#:sdk Microsoft.NET.Sdk.Web
#:property PublishAot=false
// Temel: Minimal API + API anahtarı ile kimlik doğrulama + önbellek + doğrulama.
// Kendi kendini dener ve kapanır: dotnet run 01_api.cs
using Microsoft.Extensions.Caching.Memory;

var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
builder.Services.AddMemoryCache();
var app = builder.Build();

const string ApiKey = "yalnizca-ornek";   // gerçek uygulamada sır kasasından gelir
var veritabaniOkumasi = 0;

var api = app.MapGroup("/orders").AddEndpointFilter(async (ctx, next) =>
    ctx.HttpContext.Request.Headers["X-Api-Key"] == ApiKey ? await next(ctx) : Results.Unauthorized());

api.MapGet("/{id:int}", (int id, IMemoryCache cache) =>
{
    if (id <= 0) return Results.BadRequest("id pozitif olmalı");
    var order = cache.GetOrCreate($"order:{id}", entry =>
    {
        entry.AbsoluteExpirationRelativeToNow = TimeSpan.FromSeconds(30);
        veritabaniOkumasi++;
        return new { Id = id, Durum = "Kargoda" };
    });
    return Results.Ok(order);
});

app.Urls.Add("http://127.0.0.1:0");       // boş bir port
await app.StartAsync();

var http = new HttpClient { BaseAddress = new Uri(app.Urls.First()) };
Console.WriteLine($"anahtarsız : {(int)(await http.GetAsync("/orders/1")).StatusCode}");
http.DefaultRequestHeaders.Add("X-Api-Key", ApiKey);
Console.WriteLine($"geçersiz id: {(int)(await http.GetAsync("/orders/0")).StatusCode}");
Console.WriteLine($"1. istek   : {await http.GetStringAsync("/orders/1")}");
Console.WriteLine($"2. istek   : {await http.GetStringAsync("/orders/1")}");
Console.WriteLine($"veritabanı okuma sayısı: {veritabaniOkumasi}");

await app.StopAsync();
