# Yol haritası

Sıra önemli: her adım bir öncekinin üzerine kurulur. Her adımda önce dokümanı oku, sonra kodu çalıştır, sonra kodda bir şeyi değiştirip sonucu gözle.

```mermaid
flowchart LR
  A[Temeller] --> B[Lab 01-03] --> C[Dil modelleri] --> D[Lab 04] --> E[Projeler] --> F[MERN uygulaması]
```

| # | Oku | Çalıştır | Sonunda anlayacağın |
|---|-----|----------|---------------------|
| 1 | [Yapay zeka nedir](01-temeller/01-yapay-zeka-nedir.md) | — | AI, ML, DL farkı |
| 2 | [Nöron ve sinir ağı](01-temeller/02-noron-ve-sinir-agi.md) | [Lab 01](../labs/01-perceptron/README.md) | Tek nöron neyi yapar, neyi yapamaz |
| 3 | [Eğitim ve gradient descent](01-temeller/03-egitim-ve-gradient-descent.md) | [Lab 02](../labs/02-sinir-agi-numpy/README.md), [Lab 03](../labs/03-pytorch-giris/README.md) | "Öğrenme" aslında ne |
| 4 | [Overfitting](01-temeller/04-overfitting.md), [Metrikler](01-temeller/05-metrikler.md) | [Metin sınıflandırma](../projects/metin-siniflandirma/README.md) | Modele ne zaman güvenilir |
| 5 | [Token](02-dil-modelleri/01-token.md), [Embedding](02-dil-modelleri/02-embedding.md), [Attention](02-dil-modelleri/03-attention-ve-transformer.md) | [Lab 04](../labs/04-mini-gpt/README.md) | ChatGPT benzeri modeller nasıl çalışır |
| 6 | [RAG](02-dil-modelleri/04-rag.md), [Fine-tuning](02-dil-modelleri/05-fine-tuning.md) | [Doküman sohbet](../projects/dokuman-sohbet/README.md) | Modeli kendi verinle kullanmak |
| 7 | [Mimari](03-mimari/mimari.md) | [Satış tahmini](../projects/sayisal-tahmin/README.md), [Görüntü tanıma](../projects/goruntu-tanima/README.md), uygulama | Modeli ürüne koymak |
| 8 | [Hangi dil?](04-csharp-ve-rust/01-hangi-dil.md) (isteğe bağlı) | [C#](04-csharp-ve-rust/02-csharp.md), [Rust](04-csharp-ve-rust/03-rust.md) | Modeli Python dışında çalıştırmak |

Takıldığın terim için [sözlük](sozluk.md).
