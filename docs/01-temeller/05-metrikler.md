# Metrikler: model ne kadar iyi?

Önce bir **temel model (baseline)** belirle: hep en sık sınıfı söylemek, geçen haftayı tekrarlamak gibi. Modelin bunu belirgin geçmiyorsa işe yaramıyordur.

## Sınıflandırma

100 işlemden 2'si sahtecilik olsun. "Hepsi normal" diyen model %98 doğruluk alır ama tek bir sahteciliği bile yakalayamaz.

| | Gerçek: var | Gerçek: yok |
|--|--|--|
| **Model: var** | Doğru pozitif (TP) | Yanlış alarm (FP) |
| **Model: yok** | Kaçırılan (FN) | Doğru negatif (TN) |

- **Doğruluk (accuracy):** (TP+TN) / hepsi
- **Kesinlik (precision):** TP / (TP+FP). "Alarm verdiklerimin kaçı gerçek?"
- **Duyarlılık (recall):** TP / (TP+FN). "Gerçeklerin kaçını yakaladım?"
- **F1:** kesinlik ve duyarlılığın harmonik ortalaması. **Macro-F1:** her sınıfın F1'inin eşit ağırlıklı ortalaması.

Hangisi önemli? Hastalık taramasında duyarlılık, müşteriyi haksız yere engellemede kesinlik.

## Sayısal tahmin

- **MAE:** ortalama mutlak hata (birimiyle: "ortalama 14 adet").
- **MAPE:** ortalama yüzde hata. Gerçek değer sıfıra yakınsa anlamsızlaşır.

## Arama (RAG)

- **hit@k:** doğru doküman ilk k sonuçta var mı?

## Alıştırma

TP=8, FP=2, FN=4, TN=86 için kesinlik ve duyarlılık nedir? (Cevap: %80 ve %67)
