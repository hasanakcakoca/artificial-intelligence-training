# 5. AI Ajanları

[Dizin](README.md) · Önceki: [RAG](04-rag.md) · Sonraki: [Üretim](06-uretim.md)

Ajan, yapay zekayı yardımcıdan **işi yapana** çevirir. Bu yüzden hata artık yalnız yanlış cümle değil, yanlış işlemdir.

## Konular

| Konu | Tek cümle | Kural |
|------|-----------|-------|
| Tool calling | Model çağrı ister, kodun çalıştırır | Yetkiyi araç kontrol eder |
| Ajan iş akışları | Sabit adımlar ve model kararları | [Ajan mı akış mı?](../2026-10-ai-agent-vs-workflow/README.md) |
| Planlama ve akıl yürütme | Adımları belirleme | Adım ve maliyet sınırı koy |
| Hafıza (kısa ve uzun) | Görev bağlamı ve oturumlar arası bilgi | Kişisel veriyi silinebilir tut |
| MCP | Araçları standartla sunma | [MCP ve API](../2026-11-mcp-vs-api/README.md) |
| Çok ajanlı sistem | İş bölümü | Tek ajan yetmediğini eval ile göster |

## İyi araç tasarımı

| İyi | Kötü |
|-----|------|
| `refund_order(order_id)` | `run_sql(query)` |
| Kullanıcı oturumdan alınır | Kullanıcı kimliği model parametresi |
| Kısa, net sonuç | Bütün tabloyu döndürme |
| Tekrar çağrılınca zarar vermez | Her çağrıda yeni iade |

## Örnek

[examples/05_agent.cs](examples/05_agent.cs) (Ollama ve `qwen3:8b`): sahiplik kontrolü, 1000 TL üstü için onay, adım sınırı.

```text
A-1  [refund_order -> İade yapıldı]
A-2  [refund_order -> İnsan onayına gönderildi]
B-1  [refund_order -> Sipariş bulunamadı]      (başkasının siparişi)
iade edilen: [A-1]  onay bekleyen: [A-2]
```

### Denemede yakalanan hata

`A-2` için araç yalnızca "İnsan onayına gönderildi" döndürdü. Model ise şunu yazdı:

> "A-2 siparişiniz için iade işlemi başlatıldı. İşlem insan onayına gönderildi, sonuçlar bir süre içinde e-posta veya bildirimle bildirilecektir."

**E-posta bildirimi yoktur; model uydurdu** ve durumu olduğundan ileride gösterdi. Sistem talimatında "sonucu aynen bildir" yazıyordu.

Koruma:
- İşlem durumunu kullanıcıya **kodun ürettiği metinle** göster (durum kartı), modelin cümlesiyle değil.
- Eval'de "araç sonucunda olmayan vaat var mı?" kontrolü ekle.
- Yetki ve sınır kuralları kodda kaldığı için para yanlış hareket etmedi.

Model çıktısı her çalıştırmada değişebilir.

## Hafıza tasarımı

| Tür | İçerik | Saklama |
|-----|--------|---------|
| Kısa süreli | Bu konuşma, bulunan sipariş | Bellek veya oturum |
| Uzun süreli | Dil tercihi, onaylanmış bilgiler | Veritabanı; süre ve silme yolu |

## Alıştırma

1. `get_order` sorusu sor; model hangi aracı seçiyor?
2. Onaylama adımını ekle: `pendingApproval` listesindeki iadeyi bir yönetici onaylasın.
