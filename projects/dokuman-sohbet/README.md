# Doküman sohbet (RAG)

**Gerçek iş:** şirket içi dokümanlara, prosedürlere, proje notlarına soru sormak. Her şey bilgisayarında kalır. Teori: [RAG](../../docs/02-dil-modelleri/04-rag.md).

```bash
uv run python -m dokuman_sohbet.train                  # varsayılan: bu deponun docs/ klasörü
uv run python -m dokuman_sohbet.train C:/yol/klasor    # kendi .md .txt .pdf dosyaların
uv run python -m dokuman_sohbet.predict "Overfitting nedir?"
uv run python -m dokuman_sohbet.evaluate               # docs/ için hazır sorular
```

Ollama'da `bge-m3` (arama) ve `qwen3:8b` (cevap) gerekir. Dokümanlar değişince `train` komutunu yeniden çalıştır.

## Sonuçlar

`docs/` klasöründe (57 parça) 8 soruluk testte hit@1 ve hit@3: 8/8. Dokümanlarda olmayan bir soruya ("yıllık izin politikası") model "Dokümanlarda bu bilgiyi bulamadım" dedi. Soru sayısı az ve sorular dokümanları bilerek yazıldı; kendi dokümanlarında ayrıca ölç.

## Sınırlar

Taranmış (resim) PDF'lerden metin çıkmaz. Model kaynakları yanlış yorumlayabilir; önemli kararlarda gösterilen kaynağı aç. Güvenmediğin dokümanları indeksleme (prompt injection).

## Alıştırma

`evaluate.py` içine kendi dokümanların için sorular ekle; `split` ayarını değiştirip hit@k karşılaştır.
