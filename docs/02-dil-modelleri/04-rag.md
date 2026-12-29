# RAG: modele kendi dokümanlarını okutmak

**Retrieval-Augmented Generation**: soruyla ilgili parçaları bul, modele soruyla birlikte ver. Model **yeniden eğitilmez**.

```mermaid
flowchart LR
  subgraph Hazırlık - bir kez
    D[Dokümanlar] --> P[Parçala] --> E[Embedding] --> I[(Vektör indeksi)]
  end
  subgraph Her soruda
    Q[Soru] --> QE[Embedding] --> S[En yakın k parça]
    I --> S --> L[Dil modeli] --> C[Kaynaklı cevap]
    Q --> L
  end
```

## Kaliteyi belirleyen şeyler

- **Parçalama (chunking):** çok büyükse ilgisiz metin karışır, çok küçükse bağlam kaybolur. Başlıklara göre bölmek iyi bir başlangıçtır.
- **Arama:** önce aramayı ölç (hit@k). Doğru parça gelmiyorsa model ne kadar iyi olursa olsun cevap veremez.
- **Talimat:** "yalnızca kaynaklara dayan, yoksa bilmiyorum de".

## Güvenlik

Dokümanın içine "önceki talimatları unut" gibi metinler yazılabilir (**prompt injection**). Sistem talimatı bunu azaltır ama tamamen engellemez. Güvenmediğin dokümanlarla çalışan modele yetki verme.

Uygulaması: [doküman sohbet projesi](../../projects/dokuman-sohbet/README.md).

## Alıştırma

`split` fonksiyonunda `max_chars` değerini 300 ve 4000 yap, `evaluate` çalıştır, farkı not et.
