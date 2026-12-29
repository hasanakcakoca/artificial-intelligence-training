// Mimari: MediatR olmadan CQRS, iş kuralı domain nesnesinde, basit domain olayı.
// dotnet run 02_cqrs.cs
var store = new Dictionary<string, Order> { ["A-1"] = new("A-1", DaysSinceDelivery: 10), ["A-2"] = new("A-2", 45) };
var events = new List<object>();

var requestReturn = new RequestReturnHandler(store, events);   // komut: durum değiştirir
var getOrder = new GetOrderHandler(store);                     // sorgu: yalnız okur

foreach (var id in new[] { "A-1", "A-2", "A-1" })
    Console.WriteLine($"{id}: {requestReturn.Handle(new RequestReturn(id))}");

Console.WriteLine(getOrder.Handle(new GetOrder("A-1")));
Console.WriteLine($"yayınlanan olay sayısı: {events.Count}");

record RequestReturn(string OrderId);
record GetOrder(string OrderId);
record OrderView(string Id, bool ReturnRequested);
record ReturnRequested(string OrderId);

class Order(string id, int DaysSinceDelivery)
{
    public string Id => id;
    public bool Returned { get; private set; }

    public string? RequestReturn()           // kural tek yerde
    {
        if (Returned) return "Zaten iade talebi var";
        if (DaysSinceDelivery > 14) return "İade süresi dolmuş";
        Returned = true;
        return null;
    }
}

class RequestReturnHandler(Dictionary<string, Order> store, List<object> events)
{
    public string Handle(RequestReturn command)
    {
        if (!store.TryGetValue(command.OrderId, out var order)) return "Sipariş yok";
        if (order.RequestReturn() is { } error) return error;
        events.Add(new ReturnRequested(order.Id));   // gerçek sistemde kuyruğa yazılır
        return "Talep alındı";
    }
}

class GetOrderHandler(Dictionary<string, Order> store)
{
    public OrderView? Handle(GetOrder q) =>
        store.TryGetValue(q.OrderId, out var o) ? new(o.Id, o.Returned) : null;
}
