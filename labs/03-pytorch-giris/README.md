# Lab 03: Aynı ağ, PyTorch ile

[Lab 02](../02-sinir-agi-numpy/README.md) ile aynı veri ve aynı mimari; türevleri kütüphane hesaplar, işlem ekran kartında yapılır.

```bash
uv run python labs/03-pytorch-giris/train.py
```

| Lab 02 (elle) | Lab 03 (PyTorch) |
|---------------|------------------|
| `forward()` | `model(x)` |
| `loss()` | `nn.BCEWithLogitsLoss()` |
| `gradients()` | `loss.backward()` |
| `params -= lr * grad` | `optimizer.step()` |

Bu kadar küçük bir ağda ekran kartı hız kazandırmaz; farkı [Lab 04](../04-mini-gpt/README.md) ve [görüntü tanımada](../../projects/goruntu-tanima/README.md) görürsün.

## Alıştırma

`optimizer.zero_grad()` satırını sil. Ne oluyor? (PyTorch gradient'leri üst üste toplar.)
