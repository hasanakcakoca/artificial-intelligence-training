# Yapay zeka nedir?

Klasik programlamada kuralı **sen** yazarsın. Makine öğrenmesinde (machine learning) örnekleri verirsin, kuralı **bilgisayar** çıkarır.

```mermaid
flowchart LR
  subgraph Klasik programlama
    K[Kural] --> P1[Program] --> C1[Cevap]
    V1[Veri] --> P1
  end
  subgraph Makine öğrenmesi
    V2[Veri] --> P2[Eğitim] --> M[Model = öğrenilmiş kural]
    C2[Doğru cevaplar] --> P2
  end
```

"Kargom gelmedi" mesajını `if "kargo" in mesaj` ile yakalayabilirsin. Ama "paketim nerede" ne olacak? Ya yazım hatası? Kuralları elle yazmak bir noktada sürdürülemez olur; örneklerden öğrenen model burada işe yarar.

## İç içe kavramlar

| Kavram | Ne | Örnek |
|--------|----|-------|
| Yapay zeka (AI) | "Akıllı" davranan her sistem | Satranç programı, rota bulma |
| Makine öğrenmesi (ML) | Kuralı veriden öğrenen yöntemler | Spam filtresi, satış tahmini |
| Derin öğrenme (DL) | Çok katmanlı sinir ağları | Görüntü tanıma, ses tanıma |
| Dil modeli (LLM) | Sıradaki metin parçasını tahmin eden büyük ağ | Claude, Qwen |

## Model nedir?

Model, içinde ayarlanabilir sayılar (**parametre**) olan bir fonksiyondur: `çıktı = f(girdi; parametreler)`.

- **Eğitim (training):** parametreleri, hata azalacak şekilde ayarlamak. Pahalı, bir kez veya ara sıra yapılır.
- **Çıkarım (inference):** eğitilmiş modele yeni girdi vermek. Ucuz, sürekli yapılır.

## Öğrenme türleri

- **Denetimli (supervised):** her örneğin doğru cevabı var. Bu depodaki projelerin çoğu.
- **Denetimsiz (unsupervised):** cevap yok; yapı aranır (kümeleme, anomali).
- **Öz denetimli (self-supervised):** cevap verinin kendisinden çıkar. Dil modelleri sıradaki kelimeyi tahmin ederek böyle eğitilir.
- **Pekiştirmeli (reinforcement):** deneme ve ödülle.

## Ne zaman yapay zeka kullanma?

Kural açık ve sabitse (KDV hesabı, yetki kontrolü) normal kod yaz. Model olasılık üretir ve yanılır; yanılmanın bedelini hesaba kat.

## Alıştırma

Kendi işinden üç iş seç. Her biri için yaz: girdi ne, çıktı ne, elinde doğru cevaplı kaç örnek var, hata yapılırsa ne olur?
