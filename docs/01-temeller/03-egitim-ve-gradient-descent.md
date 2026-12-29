# Eğitim ve gradient descent

## Döngü

```mermaid
flowchart LR
  A[İleri yayılım: tahmin et] --> B[Kayıp: ne kadar yanlış?]
  B --> C[Geri yayılım: her ağırlığın suçu ne?]
  C --> D[Güncelle: hatayı azaltan yöne küçük adım]
  D --> A
```

- **Kayıp (loss):** yanlışlığın tek bir sayıyla ölçüsü.
- **Gradient:** bir ağırlığı azıcık artırınca kaybın ne kadar değiştiği.
- **Gradient descent:** ağırlığı gradient'in tersine doğru güncellemek.

Sisli bir dağda en alçağa inmek gibi: çevreyi göremezsin ama ayağının altındaki eğimi hissedersin; aşağı yöne küçük bir adım atarsın.

```python
w = 0.0
for _ in range(50):
    grad = 2 * (w - 3)  # kayıp (w - 3)**2 fonksiyonunun eğimi
    w -= 0.1 * grad  # 0.1 = öğrenme oranı
print(w)  # ~3
```

## Ayarlar (hiperparametreler)

| Ayar | Küçükse | Büyükse |
|------|---------|---------|
| Öğrenme oranı (learning rate) | Çok yavaş | Sıçrar, ıraksar |
| Batch boyutu | Gürültülü adımlar | Daha fazla bellek |
| Epoch (verinin üstünden geçiş) | Az öğrenir | [Ezberleyebilir](04-overfitting.md) |

## Geri yayılım (backpropagation)

Zincir kuralının düzenli uygulanmasıdır: hata çıkıştan girişe doğru taşınır. [Lab 02](../../labs/02-sinir-agi-numpy/README.md) bunu elle yazar, [Lab 03](../../labs/03-pytorch-giris/README.md) ise PyTorch'un `loss.backward()` satırıyla yaptırır.

## Alıştırma

Yukarıdaki örnekte öğrenme oranını `0.01`, `0.9` ve `1.1` yap. Her birinde `w` nereye gidiyor, neden?
