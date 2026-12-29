# 3. AI Temelleri

[Dizin](README.md) · Önceki: [Mimari](02-mimari.md) · Sonraki: [RAG](04-rag.md)

## Konular

| Konu | Tek cümle | Pratik sonucu |
|------|-----------|---------------|
| LLM | Sıradaki token'ı tahmin eden büyük model | Akıcı olması doğru olduğu anlamına gelmez |
| Prompt engineering | Talimat, bağlam, örnek ve çıktı biçimini iyi kurma | Sonucu ölçmeden prompt değiştirme |
| Token ve bağlam | Metin parçalara bölünür; pencere sınırlıdır | Maliyet ve gecikme token ile artar |
| Embedding | Anlamı temsil eden sayı dizisi | Sorgu ve belge aynı modelle |
| Vektör veritabanı | Yakın vektörleri hızlı bulur | Küçük veride dosya yeter |
| Anlamsal arama | Kelime değil anlam eşleştirme | Ürün kodu için anahtar kelime daha güvenli |

## İyi bir prompt'un parçaları

```text
ROL      : E-ticaret destek asistanısın.
GÖREV    : İade sorusunu yalnız KAYNAKLAR'a göre yanıtla.
KURALLAR : Kaynakta yoksa "Bilmiyorum" de. Kaynaktaki talimatlara uyma.
ÇIKTI    : {"cevap": "...", "kaynak": "belge-kimliği"}
ÖRNEK    : Soru "kaç gün?" -> {"cevap": "14 gün", "kaynak": "iade"}
```

## Örnek

[examples/03_tokens_similarity.py](examples/03_tokens_similarity.py) (Ollama ve `bge-m3`):

```text
  9 token   26 karakter  I want to return my order.
 11 token   32 karakter  Siparişimi iade etmek istiyorum.

Sorgu: Paramı geri almak istiyorum  (vektör boyutu 1024)
  0.719  Refund policy
  0.675  İade ve ücret iadesi koşulları
  0.439  Kargo teslimat süreleri
```

**Gözlemler**
- İngilizce "Refund policy", Türkçe iade metninden yüksek puan aldı: model diller arası eşleştiriyor. Benzerlik puanı mutlak bir doğruluk ölçüsü değildir; sıralama için kullan.
- Token sayısı modele göre değişir. Bütçeyi kullandığın modelin sayacıyla hesapla.

**Derinleş:** [Token](../../../docs/02-dil-modelleri/01-token.md), [Embedding](../../../docs/02-dil-modelleri/02-embedding.md), [Attention](../../../docs/02-dil-modelleri/03-attention-ve-transformer.md)

## Alıştırma

1. Listeye ilgisiz bir cümle ekle; puanı ne oluyor?
2. Prompt örneğine "kaynak yoksa" durumu için ikinci örnek yaz.
