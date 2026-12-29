# Yapay Zeka Eğitimi

Yapay zekanın nasıl çalıştığını **okuyarak, sıfırdan yazarak ve gerçek işe yarayan örnekler yaparak** öğrenmek için Türkçe bir depo. Modeller kendi bilgisayarında çalışır.

**Başlangıç noktası:** [Yol haritası](docs/00-yol-haritasi.md)

## İçindekiler

| Klasör | İçerik |
|--------|--------|
| [docs/](docs/00-yol-haritasi.md) | Temeller, dil modelleri, mimari, sözlük |
| `labs/` | Küçük yapay zekalar: [perceptron](labs/01-perceptron/README.md), [sinir ağı](labs/02-sinir-agi-numpy/README.md), [PyTorch](labs/03-pytorch-giris/README.md), [mini GPT](labs/04-mini-gpt/README.md) |
| `projects/` | [Metin sınıflandırma](projects/metin-siniflandirma/README.md), [satış tahmini](projects/sayisal-tahmin/README.md), [görüntü tanıma](projects/goruntu-tanima/README.md), [doküman sohbet](projects/dokuman-sohbet/README.md) |
| [services/ml-api](services/ml-api/README.md) | Modelleri HTTP ile sunan FastAPI |
| [workspaces/examples/](workspaces/examples/README.md) | Uçtan uca örnekler: Python'da eğit, ONNX'e çevir, C# ve Rust'ta kullan |
| `runtimes/` | Aynı modeli [C#](docs/04-csharp-ve-rust/02-csharp.md) ve [Rust](docs/04-csharp-ve-rust/03-rust.md) ile çalıştırma |
| `apps/` | MERN: Express API (`server`) ve React arayüzü (`client`) |

## Gerekenler

Python 3.12 ve [uv](https://docs.astral.sh/uv/), Node 22+, Docker (MongoDB için), [Ollama](https://ollama.com). NVIDIA ekran kartı hızlandırır.

## Kurulum

```powershell
uv sync                     # Python paketleri (PyTorch birkaç GB)
npm install                 # web uygulaması
Copy-Item .env.example .env
ollama pull bge-m3          # arama / embedding  ~1.2 GB
ollama pull qwen3:8b        # sohbet             ~5.2 GB
ollama pull qwen2.5vl:7b    # fatura okuma       ~6 GB
```

## Hızlı deneme

```bash
uv run python labs/01-perceptron/perceptron.py
```

## Web uygulaması

Önce modelleri eğit ve indeksi oluştur (bir kez):

```bash
uv run python -m metin_siniflandirma.train
uv run python -m sayisal_tahmin.train
uv run python -m goruntu_tanima.train
uv run python -m dokuman_sohbet.train
```

Sonra ayrı terminallerde:

```bash
docker compose up -d                          # MongoDB
uv run uvicorn ml_api.main:app --port 8000    # model servisi
npm run dev:server                            # Express  :4000
npm run dev:client                            # React    http://127.0.0.1:5173
```

Uygulamada kimlik doğrulama yoktur; yalnızca kendi bilgisayarında çalıştır ([neden?](docs/03-mimari/mimari.md)).

## Testler

```bash
uv run pytest
npm run typecheck && npm test && npm run build
```
