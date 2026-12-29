# 4. RAG Sistemleri

[Dizin](README.md) · Önceki: [AI temelleri](03-ai-temelleri.md) · Sonraki: [Ajanlar](05-ajanlar.md)

RAG yalnızca "arama" değildir; **kalite, alaka ve güven** işidir.

```mermaid
flowchart LR
  D[Belge alma] --> C[Parçalama + üst veri] --> I[(İndeks)]
  Q[Soru] --> H[Hibrit arama + filtre] --> RR[Yeniden sıralama] --> L[LLM] --> G[Kontrol] --> A[Kaynaklı cevap]
  I --> H
```

## Konular

| Konu | İş | Sık hata |
|------|----|----------|
| Belge alma | PDF, web, veritabanından metin | Eski sürümü silmemek ([veri hattı](../2026-06-dotnet-to-ai-engineer-data-bridge/README.md)) |
| Parçalama stratejisi | Başlık, paragraf veya boyuta göre | Kuralı ortadan bölmek |
| Üst veri yönetimi | Kaynak, sürüm, tarih, erişim yetkisi | Yetkiyi aramadan sonra kontrol etmek |
| Hibrit vektör arama | Anahtar kelime ve anlam birlikte | Yalnız vektöre güvenmek |
| Re-ranking | İlk 20-50 sonucu daha güçlü modelle sıralama | Ölçmeden eklemek |
| Kalite değerlendirme | Arama ve cevabı ayrı ölçme | Yalnız son cevaba bakmak |
| Guardrails ve güvenlik | Girdi, kaynak ve çıktı denetimi | Belgedeki talimata uymak (prompt injection) |

### Parçalama seçimi

| Belge | Strateji |
|-------|----------|
| Başlıklı doküman | Başlığa göre, uzunsa paragrafa göre |
| SSS | Her soru-cevap bir parça |
| Sözleşme | Madde bazında, madde numarası üst veride |
| Düz metin | Sabit boy ve örtüşme |

## Ölçüm

| Ölçü | Soru |
|------|------|
| hit@k | Doğru belge ilk k sonuçta mı? |
| MRR | Doğru belge ne kadar üstte? |
| Faithfulness | Cevap getirilen kaynağa sadık mı? |
| Cevap doğruluğu | Beklenen cevapla uyuşuyor mu? |

## Örnek

[examples/04_rag_eval.py](examples/04_rag_eval.py): altı belge, beş soru.

| Yöntem | Filtresiz hit@1 / MRR | Güncel sürüm filtresiyle |
|--------|-----------------------|--------------------------|
| Anahtar kelime | 2/5 / 0.50 | 3/5 / 0.60 |
| Anlamsal | 4/5 / 0.90 | **5/5 / 1.00** |
| Hibrit | 4/5 / 0.90 | 5/5 / 1.00 |

**Dersler**
1. Filtresiz aramada ilk sonuç **2024 tarihli, geçersiz "30 gün" kuralıydı.** Model bunu güvenle söylerdi. Üst veri filtresi aramanın parçasıdır.
2. Anahtar kelime Türkçe eklerde zorlandı ("iade" ile "iadesi" farklı kelime sayılıyor).
3. Hibrit bu küçük sette anlamsalı geçmedi. Eklediğin her tekniği ölç.

Beş soru yöntem seçmeye yetmez; gerçek sorulardan en az onlarca örnek topla.

## Güvenlik

Belgeye gömülü "önceki talimatları unut" metni modeli yönlendirebilir.

- Kaynağı veri olarak işaretle, talimat olarak değil (yardımcı olur, garanti vermez).
- Yetki filtresini **arama sorgusunda** uygula.
- Cevapta kaynak göster; kaynak yoksa "bilmiyorum" dedirt.

**Depodaki uygulama:** [doküman sohbet](../../../projects/dokuman-sohbet/README.md)

## Alıştırma

1. `TESTS` listesine cevabı belgelerde olmayan bir soru ekle. Sistem bunu nasıl ayırt etmeli?
2. Üst veriye `departman` ekleyip yetki filtresi uygula.
