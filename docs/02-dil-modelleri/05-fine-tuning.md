# Fine-tuning: hazır modeli uyarlamak

Sıfırdan büyük model eğitmek çok pahalıdır. Hazır bir modelin ağırlıklarından başlayıp kendi verinle devam edersin.

## Hangisi ne zaman?

| Yöntem | Ne zaman | Maliyet |
|--------|----------|---------|
| Daha iyi talimat (prompt) | **Her zaman ilk bunu dene** | Yok |
| [RAG](04-rag.md) | Model bilgiyi bilmiyor veya bilgi sık değişiyor | Düşük |
| Fine-tuning | Belirli bir üslup/biçim/görev tutarlı olsun | Orta–yüksek |

Fine-tuning bilgi eklemek için zayıf bir yoldur; davranış öğretmek için iyidir.

## Türleri

- **Son katmanı eğitmek (transfer learning):** gövde dondurulur. Bu depoda [görüntü tanıma](../../projects/goruntu-tanima/README.md) `transfer.py` bunu yapar.
- **LoRA:** büyük modelin yanına küçük ek matrisler eğitilir; 16 GB ekran kartında küçük dil modelleri için uygulanabilir.
- **Tam fine-tuning:** tüm ağırlıklar güncellenir; en pahalısı.

Bu depoda dil modeli fine-tuning örneği **yoktur**; sonraki adım olarak Hugging Face `peft` kütüphanesiyle denenebilir.

## Alıştırma

`transfer.py` için kendi fotoğraflarından iki sınıflık bir klasör hazırla (her sınıfta en az 30 resim) ve eğit.
