# Mimari ve klasör yapısı

```mermaid
flowchart LR
  R[React<br/>apps/client :5173] --> E[Express<br/>apps/server :4000]
  E --> DB[(MongoDB :27017)]
  E --> F[FastAPI<br/>services/ml-api :8000]
  F --> P[projects/*<br/>eğitilmiş modeller]
  F --> O[Ollama :11434]
```

## Kararlar ve nedenleri

| Karar | Neden |
|-------|-------|
| React, Python servisine doğrudan bağlanmaz | Doğrulama, kayıt ve ileride yetkilendirme tek kapıdan (Express) geçer |
| Model kodu `projects/`, HTTP kodu `services/` | Model HTTP'siz de çalışır ve test edilir; mantık tek yerde |
| `train` ve `predict` ayrı | Eğitim seyrek ve pahalı, tahmin sık ve ucuz |
| Özelliğe göre klasör (`modules/text`, `features/text`) | Bir özelliği değiştirirken tek yere bakılır |
| `createApp(deps)` | Testler MongoDB ve model olmadan çalışır |
| `data/`, `artifacts/` git dışında | Büyük dosyalar ve kişisel veri depoya girmez |
| Vektörler NumPy dosyasında | Birkaç bin parçaya kadar yeterli; büyürse vektör veritabanı |

## Klasörler

```
docs/       anlatım
labs/       sıfırdan küçük modeller (bağımsız, öğrenme amaçlı)
projects/   gerçek hayat örnekleri: src/<paket>/{data,train,evaluate,predict}.py + tests/
services/   ml-api (FastAPI)
apps/       server (Express), client (React)
runtimes/   aynı modeli C# ve Rust ile çalıştıran örnekler
            (projects/ortak: ortak ayarlar ve Ollama istemcisi)
```

## Üretime çıkmadan önce eksik olanlar

Bu depo öğrenme amaçlıdır ve yalnızca `127.0.0.1` üzerinde çalışır. İnternete açmadan önce en azından:

- Kimlik doğrulama ve yetkilendirme, istek sınırı (rate limit), HTTPS
- MongoDB için kullanıcı/parola
- Kişisel veri (KVKK): kayıt geçmişinde ne tutulduğu, saklama süresi
- Model izleme: skorlar zamanla düşer (data drift); düzenli yeniden ölçüm
- `.joblib` dosyalarını yalnızca kendin ürettiysen yükle: yüklemek kod çalıştırabilir

## Yeni bir özellik eklemek

1. `projects/<ad>/` altında `data → train → evaluate → predict` yaz, baseline ile ölç.
2. Paketi `pyproject.toml` listelerine ekle, `uv sync`.
3. `ml-api`'ye bir uç nokta, `server`'a bir modül, `client`'a bir ekran ekle.
