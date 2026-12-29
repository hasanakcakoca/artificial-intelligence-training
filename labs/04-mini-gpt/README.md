# Lab 04: Mini GPT

ChatGPT benzeri modellerin yapısının çok küçük hali: karakter düzeyinde, 3 bloklu transformer. Teori: [Token](../../docs/02-dil-modelleri/01-token.md), [Attention ve transformer](../../docs/02-dil-modelleri/03-attention-ve-transformer.md).

```bash
uv run python labs/04-mini-gpt/train.py
uv run python labs/04-mini-gpt/train.py --file metnim.txt --steps 5000
```

| Dosya | İçerik |
|-------|--------|
| `model.py` | Self-attention, transformer bloğu, metin üretimi |
| `train.py` | Eğitim döngüsü: hedef = bir sonraki karakter |
| `corpus.py` | Örnek Türkçe metin üretici |

Eğitimden önce çıktı rastgele harflerdir; eğitim ilerledikçe kelimeler ve cümle kalıbı ortaya çıkar. Model hiçbir dil kuralı bilmez; yalnızca sıradaki karakteri tahmin etmeyi öğrenir.

Sınırı: örnek metin birkaç kalıptan üretildiği için model yalnızca o kalıpları konuşur. Büyük modellerden farkı yapıdan çok **ölçek** (parametre ve veri) ve sonradan yapılan talimat eğitimidir.

## Alıştırma

1. `--steps 100` ile `--steps 3000` çıktısını karşılaştır.
2. `generate` sıcaklığını 0.2 ve 1.5 yap.
