---
title: .NET Geliştiricisine AI İçin Ne Kadar Python Gerekir?
original_title: ".NET Developers: How Much Python Do You Actually Need for AI?"
type: post
platform: linkedin
shared_by:
author: Rahul Sahay
source_id: "7519642342212091904"
source_url: https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7519642342212091904/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [dotnet, csharp, python, ml, roadmap]
status: draft
---

# AI İçin Ne Kadar Python?

## Kısa özet

.NET tecrübeni bırakma; yanına **AI işine yetecek kadar** Python ekle. Aşamaların tamamı için: [.NET geliştiricisinden AI mühendisine](../2026-10-dotnet-developer-to-ai-engineer/README.md).

Görsel (yalnızca yerelde): [source.png](source.png)

## Üç seviye

| Seviye | Hedefin | Python'dan yeterli olan |
|--------|---------|-------------------------|
| 1. LLM uygulaması | Hazır modeli ürüne bağlamak | Neredeyse gerekmez; C# yeter |
| 2. Örnekleri okumak ve model kullanmak | Hazır kodu uyarlamak | Sözdizimi, sanal ortam, NumPy ve pandas temeli |
| 3. Model eğitmek | Kendi modelini kurmak ve ölçmek | scikit-learn, PyTorch temeli |

Bu seviyeler görselde yok; benim sadeleştirmem.

## C# bilene Python

| C# | Python |
|----|--------|
| `var x = 5;` | `x = 5` |
| `List<int>` | `list[int]` |
| `Dictionary<string,int>` | `dict[str, int]` |
| `items.Where(x => x > 0).Select(x => x * 2)` | `[x * 2 for x in items if x > 0]` |
| `record Order(string Id, int Days);` | `@dataclass class Order` |
| `using var f = ...` | `with open(...) as f:` |
| NuGet ve `.csproj` | uv veya pip ve `pyproject.toml` |

**Tuzaklar:** girinti sözdiziminin parçasıdır; tip ipuçları çalışma anında zorlanmaz.

## Küçük alıştırma: pandas

İade oranını kategoriye göre hesapla (C#'taki `GroupBy` karşılığı):

```python
import pandas as pd

df = pd.DataFrame({
    "kategori": ["elektronik", "elektronik", "giyim", "giyim", "giyim"],
    "iade":     [1, 0, 1, 1, 0],
})
print(df.groupby("kategori")["iade"].mean().round(2))
```

Çıktı: elektronik 0.50, giyim 0.67.

## Bu depoda sırayla

1. [Perceptron](../../../labs/01-perceptron/README.md): düz Python
2. [NumPy ile sinir ağı](../../../labs/02-sinir-agi-numpy/README.md)
3. [PyTorch giriş](../../../labs/03-pytorch-giris/README.md)
4. [Python'da eğit, C#'ta kullan](../../../workspaces/examples/README.md)
5. Ayrıntı: [Hangi dil?](../../../docs/04-csharp-ve-rust/01-hangi-dil.md)

## Best practice

| Yap | Yapma |
|-----|-------|
| Proje ihtiyacına göre Python öğren | Bütün ekosistemi önceden öğrenmeye çalışmak |
| Her projede sanal ortam ve kilit dosyası kullan | Paketleri genel ortama kurmak |
| Deneyden sonra kodu dosyaya ve teste taşı | Üretimi notebook'ta bırakmak |

**Kontrol listesi**

- [ ] Hedef seviyemi seçtim
- [ ] Bir veri setini yükleyip özetleyebiliyorum
- [ ] Bağımlılıklar `pyproject.toml` içinde

## Görselle ilgili notlar

- **FastAPI "gerekmez" denmiş, ama duruma bağlı.** Python'daki bir modeli servis olarak sunacaksan işe yarar; bu depodaki [ML API](../../../services/ml-api/README.md) öyle yapıyor.
- **LangChain ve LangGraph zorunlu değil.** .NET tarafında [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) var; küçük bir ajan çatısız da yazılır.
- **Hugging Face ve PyTorch** yalnızca modelle doğrudan çalışacaksan erken gerekir.

## Kendini dene

1. Alıştırmaya her kategorideki sipariş sayısını ekle.
2. Kendi hedefin hangi seviye? İlerideki iki haftada neyi yapacaksın?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| .NET 10 (LTS) | 2025 | R | ✅ güncel | Desteği Kasım 2028'e kadar. En yeni sürüm .NET 11 (Kasım 2026, STS) |
| Microsoft Agent Framework | 2025 | D | ✅ güncel |  |

**Bugün için best practice:** .NET tarafında ajan için Agent Framework veya `Microsoft.Extensions.AI`.

## Kaynaklar

Açıklamalar genel bilgiye dayanır (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/feed/update/urn:li:groupPost:85746-7519642342212091904/)
