# Attention ve transformer

## Dil modeli ne yapar?

Tek bir şey: **sıradaki token'ın olasılığını** tahmin eder. Seçilen token metne eklenir ve işlem tekrarlanır.

```mermaid
flowchart LR
  P["'Ankara Türkiye'nin'"] --> M[model] --> O["başkenti %90 · en %4 · … (temsili)"]
  O --> S[birini seç] --> P
```

## Attention (dikkat)

"Ali topu Ayşe'ye attı çünkü **o** hazırdı." "O" kim? Her token, önceki token'ların hangisine ne kadar bakacağını öğrenir.

Her token üç vektör üretir:

- **Query (q):** ne arıyorum?
- **Key (k):** bende ne var?
- **Value (v):** seçilirsem ne aktarırım?

```
dikkat = softmax(q · k / √d) · v
```

Dil üretiminde **nedensel maske (causal mask)** vardır: bir token geleceği göremez.

## Transformer bloğu

```mermaid
flowchart TB
  G[token + konum embedding] --> A[çok başlı self-attention]
  A --> B[küçük sinir ağı - MLP]
  B --> C{blok tekrarı}
  C --> D[sıradaki token olasılıkları]
```

Her adımda girdi çıktıya eklenir (residual bağlantı); derin ağın eğitilebilmesini sağlar. Büyük modeller aynı bloğu onlarca kez üst üste koyar. [Lab 04](../../labs/04-mini-gpt/README.md) 3 bloklu küçük bir tanesini eğitir.

## Sıcaklık (temperature)

Düşük: en olası token'ı seçer, tutarlı. Yüksek: çeşitli ama daha çok hata. Bu depoda doküman cevapları için `0` kullanılır.

## Neden uydurur (hallucination)?

Model doğruyu aramaz, **olası devamı** üretir. Bilmediği konuda da akıcı bir devam vardır. Çare: kaynak vermek ([RAG](04-rag.md)) ve cevabı doğrulamak.

## Alıştırma

`labs/04-mini-gpt/model.py` içinde `is_causal=True` değerini `False` yap ve eğit. Kayıp çok düşer ama üretilen metin bozulur. Neden?
