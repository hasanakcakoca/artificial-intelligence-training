# Metin sınıflandırma: destek taleplerini yönlendirme

**Gerçek iş:** gelen e-posta veya talebi doğru ekibe göndermek (fatura, kargo, teknik, iade, hesap).

```bash
uv run python -m metin_siniflandirma.train
uv run python -m metin_siniflandirma.evaluate
uv run python -m metin_siniflandirma.predict "paketim nerede kaldı"
```

`train` ve `evaluate` embedding için Ollama'da `bge-m3` ister.

## İki yaklaşım

- **TF-IDF + lojistik regresyon:** harf parçalarını sayar. Çok hızlı, Ollama gerektirmez.
- **Embedding + lojistik regresyon:** anlam vektörü kullanır; eğitimde hiç görmediği ifadeleri daha iyi tanır.

Test verisi, eğitimde kullanılmayan cümle kalıplarından üretilir ([neden?](../../docs/01-temeller/04-overfitting.md)).

## Sonuçlar

Eğitimde görülmeyen cümle kalıplarında (300 örnek, 5 sınıf):

| Model | Doğruluk | Macro-F1 |
|-------|----------|----------|
| Temel (hep aynı sınıf) | %20.0 | 0.067 |
| TF-IDF | %39.7 | 0.357 |
| Embedding | %88.0 | 0.877 |

Fark bu projenin asıl dersi: TF-IDF gördüğü harf parçalarına bağlıdır, embedding yeni ifadelerin anlamını yakalar.

Veri sentetiktir; bu sayılar gerçek taleplerindeki başarıyı **göstermez**.

## Kendi verinle

`data/train.csv` ve `data/test.csv` dosyalarını `text,label` sütunlarıyla değiştir, `train` ve `evaluate` çalıştır. Kategoriler verinden okunur. Sınıf başına 50 gerçek örnekle başlamak makul. Kişisel verileri (ad, telefon, adres) temizle.

## Alıştırma

Düşük güvenli tahminleri (ör. %50 altı) "insan baksın" diye ayıran bir kural ekle ve test verisinde kaç tanesinin buna düştüğünü say.
