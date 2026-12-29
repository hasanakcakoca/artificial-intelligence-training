---
title: MCP ve API Farkı
original_title: MCP vs API
type: post
platform: linkedin
shared_by: GenAI.works
author: GenAI.works
source_id: "7524852337618653184"
source_url: https://www.linkedin.com/posts/you-dont-pick-mcp-or-an-api-you-put-mcp-share-7524852337618653184-3Q5J/
published_at: 2026-11
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [mcp, api, agent, tools, security]
status: verified
---

# MCP ve API

## Kısa özet

İkisi rakip değil. **API** yazılımların birbiriyle konuşma yoludur. **MCP** (Model Context Protocol), yapay zeka uygulamalarının araçları **keşfedip çağırdığı** standart katmandır ve çoğunlukla mevcut API'nin üstüne kurulur.

Görsel (yalnızca yerelde): [source.png](source.png)

```mermaid
flowchart LR
  A[AI uygulaması] -- MCP --> S[MCP sunucusu] -- HTTP --> P[Senin API'n] --> D[(Veri)]
  W[Web ve mobil uygulama] -- HTTP --> P
```

## Karşılaştırma

| | API | MCP |
|---|-----|-----|
| Kim çağırır | Programcının yazdığı kod | Model karar verir, uygulama çağırır |
| Keşif | Geliştirici dokümanı okur | `tools/list` ile çalışma anında |
| Çağrı | Her uç nokta için ayrı kod | `tools/call` ile ortak biçim |
| Taşıma | Çoğunlukla HTTPS | stdio (yerel) veya Streamable HTTP |
| Uygun olduğu yer | Uygulamalar arası her iş | Aynı yeteneği birden çok AI uygulamasına sunmak |

MCP sunucusu araçların yanında **resources** (okunacak veri) ve **prompts** (hazır istem) de sunabilir.

## Örnek: iade sistemi

Elinde zaten `GET /orders/{id}` ve `POST /returns` uçları var. MCP sunucusu bunları ajana **iş diliyle** açar.

```python
from mcp.server import MCPServer
from mcp.types import ToolAnnotations

mcp = MCPServer("iade")

# Gerçek uygulamada burada kendi API'ni çağırırsın
ORDERS = {"A-1042": {"urun": "Kulaklık", "gun": 10, "iade_suresi": 14}}


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def iade_uygunlugu(siparis_no: str) -> str:
    """Bir siparişin iade edilip edilemeyeceğini söyler."""
    order = ORDERS.get(siparis_no)
    if order is None:
        return "Sipariş bulunamadı."
    if order["gun"] > order["iade_suresi"]:
        return "İade süresi dolmuş."
    return f"{order['urun']} iade edilebilir."


if __name__ == "__main__":
    mcp.run()
```

Python SDK 2.x içindir (`pip install "mcp>=2"`). Eski 1.x sürümünde sınıf adları farklıdır.

## Görseldeki 4 kural

| Kural | Neden | Örnek |
|-------|-------|-------|
| Kimlik doğrulama ve iş kuralı API'de kalsın | MCP'yi atlayan istek de aynı kontrolden geçsin | 14 gün kuralı API'de de zorunlu |
| Uç nokta başına değil, iş başına araç | Model daha az adımda doğru aracı seçer | 3 uç yerine `iade_uygunlugu` |
| Az araç aç | Araç tanımları bağlamı doldurur | Anthropic bir örnekte 58 aracın yaklaşık 55 bin token tuttuğunu yazdı |
| Okuma ve yazmayı etiketle | İstemci riskli işte onay isteyebilsin | `readOnlyHint`, `destructiveHint` |

## Güvenlik notu

`readOnlyHint` ve `destructiveHint` yalnızca **ipucudur**, koruma sağlamaz. MCP şemasına göre istemciler güvenilmeyen sunucudan gelen etiketlere dayanarak karar vermemelidir. Gerçek koruma:

- Salt okuma işine salt okuma yetkili hesap ver.
- Para ve silme işlemlerinde insan onayı iste.
- Yalnızca güvendiğin sunucuları bağla.

Varsayılanlar temkinlidir: etiket verilmezse araç salt okunur **sayılmaz** (`readOnlyHint: false`) ve yıkıcı olabilir (`destructiveHint: true`).

## Ne zaman MCP'ye gerek yok?

Tek bir uygulaman ve birkaç sabit fonksiyonun varsa, modele doğrudan araç tanımı vermek yeterlidir.

**Sık hata:** Bütün API'yi otomatik olarak araca çevirmek.

## Best practice

| Yap | Yapma |
|-----|-------|
| Yetki ve iş kuralını API'de tut | MCP sunucusunu tek güvenlik katmanı yapmak |
| İşe yönelik az sayıda araç aç | Her uç noktayı araca çevirmek |
| Yalnız güvendiğin sunucuyu bağla | İpucu etiketlerine güvenlik diye dayanmak |

**Kontrol listesi**

- [ ] Okuma araçları salt okuma yetkili
- [ ] Yazma işleminde onay var
- [ ] Araç çağrıları loglanıyor

## Görsele dair not

Şemadaki Drive ve Postgres sunucuları örnektir. MCP deposundaki eski Postgres ve Google Drive **referans** sunucuları arşivlenmiştir ([Araç haritası](../2026-12-modern-ai-ecosystem-tools/README.md)).

## Kendini dene

1. Web uygulaman için MCP gerekir mi?
2. `iade_baslat` aracına hangi etiketleri verirsin, başka hangi önlemi alırsın?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| MCP | 2024 | R | ✅ güncel | Güncel şema sürümü 2026-07-28 |
| MCP referans sunucuları (Slack, Postgres, Drive) | 2024 | R | ⚠️ eski veya değişti | Arşivlendi; bakımı yapılan sunucu kullan |
| MCP Python SDK 1.x (`FastMCP`) | 2024 | R | ⚠️ eski veya değişti | SDK 2.x'te `MCPServer` |

**Bugün için best practice:** Yeni sunucuyu SDK 2.x ile yaz; uzak sunucuda Streamable HTTP kullan.

## Kaynaklar

**Doğrulama (2026-12-29):** `tools/list`, `tools/call`, stdio ve Streamable HTTP, resources ve prompts, etiket tanımları, 58 araç rakamı ve SDK söz dizimi resmi kaynaklarla karşılaştırıldı. Yorumlar, best practice maddeleri ve kurgu örnek editoryaldir. LinkedIn sayfası açılmadı.

- [Orijinal paylaşım](https://www.linkedin.com/posts/you-dont-pick-mcp-or-an-api-you-put-mcp-share-7524852337618653184-3Q5J/)
- [Advanced tool use (Anthropic)](https://www.anthropic.com/engineering/advanced-tool-use)
- [MCP](https://modelcontextprotocol.io), [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP mimarisi](https://modelcontextprotocol.io/docs/learn/architecture)
