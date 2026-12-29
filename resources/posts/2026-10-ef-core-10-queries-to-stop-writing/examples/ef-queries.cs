#:package Microsoft.EntityFrameworkCore.Sqlite@10.*
#:property PublishAot=false
using Microsoft.Data.Sqlite;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Logging;

var conn = new SqliteConnection("Data Source=:memory:");
conn.Open();
var sql = 0;
Db Yeni() => new(conn, () => sql++);

using (var db = Yeni())
{
    db.Database.EnsureCreated();
    var ayse = new Customer { Name = "Ayşe" };
    db.AddRange(
        new Order { Customer = ayse, Total = 100, TenantId = 1 },
        new Order { Customer = new Customer { Name = "Mehmet" }, Total = 200, TenantId = 1 },
        new Order { Total = 300, TenantId = 1 },
        new Order { Total = 400, TenantId = 1, IsDeleted = true },
        new Order { Total = 500, TenantId = 2 });
    db.SaveChanges();
}

using (var db = Yeni())   // 3: lazy loading kapalıyken navigation
{
    var orders = await db.Orders.ToListAsync();
    Console.WriteLine($"Include yok, Customer null olan: {orders.Count(o => o.Customer is null)}/{orders.Count}");
}

using (var db = Yeni())   // 3: projeksiyon tek sorgu
{
    sql = 0;
    var rows = await db.Orders.Select(o => new { o.Id, Ad = o.Customer == null ? "N/A" : o.Customer.Name }).ToListAsync();
    Console.WriteLine($"Projeksiyon sorgu sayısı: {sql}, satır: {rows.Count}");
}

using (var db = Yeni())   // 6: LeftJoin
{
    var rows = await db.Orders
        .LeftJoin(db.Customers, o => o.CustomerId, c => c.Id,
                  (o, c) => new { o.Id, Ad = c == null ? "N/A" : c.Name })
        .ToListAsync();
    Console.WriteLine("LeftJoin: " + string.Join(", ", rows.Select(r => r.Ad)));
}

using (var db = Yeni())   // 7: adlandırılmış filtreler
{
    Console.WriteLine($"Filtreli: {await db.Orders.CountAsync()}");
    Console.WriteLine($"SoftDelete kapalı: {await db.Orders.IgnoreQueryFilters(["SoftDelete"]).CountAsync()}");
    Console.WriteLine($"Tüm filtreler kapalı: {await db.Orders.IgnoreQueryFilters().CountAsync()}");
}

using (var db = Yeni())   // 4: ExecuteUpdate change tracker'ı atlar
{
    var izlenen = await db.Orders.OrderBy(o => o.Id).FirstAsync();
    sql = 0;
    var n = await db.Orders.ExecuteUpdateAsync(s => s.SetProperty(o => o.Total, o => o.Total + 1));
    var db_deger = await db.Orders.Where(o => o.Id == izlenen.Id).Select(o => o.Total).SingleAsync();
    Console.WriteLine($"Güncellenen: {n}, bellekteki: {izlenen.Total}, veritabanındaki: {db_deger}");
}

using (var db = Yeni())   // 5: ExecuteDelete
{
    var n = await db.Orders.Where(o => o.Total > 250).ExecuteDeleteAsync();
    Console.WriteLine($"Silinen: {n}, kalan (hepsi): {await db.Orders.IgnoreQueryFilters().CountAsync()}");
}

class Customer { public int Id { get; set; } public string Name { get; set; } = ""; }
class Order
{
    public int Id { get; set; }
    public int? CustomerId { get; set; }
    public Customer? Customer { get; set; }
    public int Total { get; set; }
    public int TenantId { get; set; }
    public bool IsDeleted { get; set; }
}
class Db(SqliteConnection conn, Action onSql) : DbContext
{
    private readonly int _tenantId = 1;
    public DbSet<Order> Orders => Set<Order>();
    public DbSet<Customer> Customers => Set<Customer>();
    protected override void OnConfiguring(DbContextOptionsBuilder o) =>
        o.UseSqlite(conn).LogTo(_ => onSql(), [Microsoft.EntityFrameworkCore.Diagnostics.RelationalEventId.CommandExecuted]);
    protected override void OnModelCreating(ModelBuilder b) =>
        b.Entity<Order>()
            .HasQueryFilter("SoftDelete", o => !o.IsDeleted)
            .HasQueryFilter("Tenant", o => o.TenantId == _tenantId);
}
