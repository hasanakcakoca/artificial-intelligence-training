---
title: Ücretsiz Yapay Zeka Kursları
original_title: En iyi ÜCRETSİZ Yapay Zeka Kursları
type: post
platform: LinkedIn
shared_by: Uğur Eroğlu
author: Andreas Horn
source_id: "7439570966092918784"
source_url: https://www.linkedin.com/posts/ugur-eroglu_yapay-zeka-alan%C4%B1nda-10-harika-kurs-kurslar%C4%B1n-share-7439570966092918784-5_JN/
published_at: 2026-03
accessed_at: 2026-12-30
checked_at: 2026-12-30
language: tr
source_language: tr
tags: [kurs, ogrenme-yolu, sertifika]
status: draft
---

# Ücretsiz Yapay Zeka Kursları

## Kısa özet

Paylaşım, on kurumun öğrenme sayfasını listeliyor ve "hepsi tamamen ücretsiz, kurslara asla para ödemeyin" diyor. Liste iyi bir başlangıç noktası. "Tamamen ücretsiz" iddiası ise **doğru değil**: bazı sağlayıcılarda sertifika, laboratuvar, sınav veya kursun kendisi ücretli.

## Bağlantılar ve gerçek durum

Kontrol tarihi 2026-12-30. On adresin hepsi açıldı (HTTP 200).

| Sağlayıcı | Kullanılacak adres | Ücretsiz olan | Ücretli veya dikkat | Dayanak |
|---|---|---|---|---|
| Anthropic | [academy.claude.com](https://academy.claude.com/) | Claude ve AI kursları | Eski adres anthropic.skilljar.com hâlâ açılıyor; kapanacağı yalnızca üçüncü taraf kaynaklarda yazıyor | Resmi sayfa |
| Google | [grow.google/ai](https://grow.google/ai) | Bazı atölyeler (ör. eğitimciler, işletme sahipleri, öğrenciler) | Kariyer sertifikaları ücretli; AI Essentials için aramada $49 görüldü, resmi sayfada doğrulanamadı | Resmi sayfa + arama |
| Meta | [ai.meta.com/resources](https://ai.meta.com/resources/) | Araçlar, modeller, veri setleri, yayınlar | **Kurs sayfası değil** | Resmi sayfa |
| NVIDIA | [Self-paced courses](https://www.nvidia.com/en-us/training/self-paced-courses/) | "Birçok popüler" kendi hızında kurs | Kalanı ücretli (aramada 30 $'dan başlıyor). Görseldeki adres artık **CUDA sayfasına** yönleniyor | Resmi sayfa + arama |
| Microsoft | [Microsoft Learn](https://learn.microsoft.com/en-us/training/) | Eğitim modülleri | Sertifika sınavları ücretli | Arama |
| OpenAI | [OpenAI Academy](https://academy.openai.com/) | Kurslar (ChatGPT hesabı gerekir) | Tamamlama belgesi resmi sertifikasyon **değil** | Resmi yardım sayfası |
| IBM | [SkillsBuild](https://skillsbuild.org/) | Kurslar ve dijital rozetler | Belirgin bir ücret bulunmadı | Arama |
| AWS | [Skill Builder](https://skillbuilder.aws/) | 900+ kendi hızında dijital kurs | Bireysel abonelik aylık 29 $, yıllık 449 $ | Resmi sayfa |
| DeepLearning.AI | [deeplearning.ai](https://www.deeplearning.ai/) | Tüm ders videoları | Sertifika, quiz ve notlu ödevler Pro üyelikte; laboratuvar ücretsizde sınırlı | Resmi sayfa |
| Hugging Face | [huggingface.co/learn](https://huggingface.co/learn) | Uygulamalı kurslar (LLM, Agents, MCP) | Belirgin bir ücret bulunmadı | Resmi sayfa |

"Arama" dayanaklı satırlar resmi sayfadan doğrulanmadı. Fiyat ve koşullar sık değişir; kayıt olmadan önce sayfaya bak.

## Rol bazlı öğrenme yolu

Onunu birden açma. Hedefine göre iki kaynak seç. Bu sıralama benim önerim, görselde yok.

```mermaid
flowchart TD
    A{Hedefin ne?} -->|AI'ı işte kullanmak| B[OpenAI Academy veya Anthropic Academy]
    A -->|.NET ile AI uygulaması| C[Microsoft Learn, sonra Anthropic Academy]
    A -->|LLM, RAG, ajan derinliği| D[Hugging Face, sonra DeepLearning.AI]
    A -->|Bulutta yayınlamak| E[AWS Skill Builder veya Microsoft Learn]
    A -->|GPU ve model sunumu| F[NVIDIA]
```

.NET geliştiricisi için pratik sıra:

1. Microsoft Learn'de AI ve .NET modülleri.
2. Anthropic Academy'de API ve MCP kursları.
3. Hugging Face MCP veya Agents kursu (biraz Python gerekir: [ne kadar Python](../2026-10-how-much-python-for-dotnet-developers/README.md)).
4. Öğrendiğini [.NET + AI yol haritasındaki](../2026-06-dotnet-ai-roadmap/README.md) örneklerle uygula.

## Örnek: bağlantıları yeniden kontrol et

Kurs adresleri taşınır. [check_links.py](examples/check_links.py) on adresi dener ve yönlendirmeleri gösterir:

```bash
uv run examples/check_links.py
```

`200` yalnızca sayfanın açıldığını gösterir. Doğru sayfa olduğunu göstermez; NVIDIA adresi buna örnek.

## Best practice

| Yap | Yapma |
|-----|-------|
| Önce hedefini yaz, sonra kurs seç | On platforma birden kaydolma |
| Aynı anda tek kurs bitir | Sertifika biriktirmeyi öğrenmek sanma |
| Her kurstan sonra küçük, çalışan bir proje yap | Yalnız video izleme |
| Kayıttan önce ücret ve sertifika koşulunu oku | "Ücretsiz" başlığına güvenme |
| Üreticiye bağlı kursu o üreticinin bakışı olarak oku | Bir ürünü tek seçenek sanma |
| Ücretli sınavı ancak işine yarayacaksa al | "Asla para ödeme" kuralını ezbere uygulama |

**Kontrol listesi**

- [ ] Hedef rolümü yazdım.
- [ ] En fazla iki kaynak seçtim.
- [ ] Ücretsiz kısmın neyi kapsadığını kontrol ettim.
- [ ] Kursun güncellenme tarihine baktım.
- [ ] Sonunda çalışan bir örnek ürettim.

## Eksikler ve yorumum

- Kursların seviyesi, süresi, dili ve ön koşulu yazmıyor.
- "Ücretsiz" sözü videoyu, laboratuvarı, sertifikayı ve sınavı ayırmıyor.
- Sağlayıcıların çoğu kendi ürününü öğretiyor. Temel kavramlar için üreticiden bağımsız kaynak da kullan.
- Temel matematik ve klasik makine öğrenmesi için ayrı bir öneri yok.

## Güncellik

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| "Hepsi tamamen ücretsiz" | 2026 | Resmi sayfa | ❌ Hatalı | AWS ve DeepLearning.AI'da ücretli katman var |
| Anthropic Skilljar adresi | 2026 | Resmi sayfa + arama | ⚠️ Değişmiş | Claude Academy kullan |
| NVIDIA developer adresi | 2026 | Test | ⚠️ Değişmiş | CUDA sayfasına yönleniyor |
| Meta "kurs" adresi | 2026 | Resmi sayfa | ❌ Hatalı | Kaynak sayfası, kurs değil |
| Diğer yedi adres | 2026 | Test | ✅ Açılıyor | İçerik kalitesi değerlendirilmedi |

**Bugün için best practice:** listeyi adres defteri olarak kullan, ücret bilgisini her kayıtta sayfadan yeniden oku.

## Kendini dene

1. Bir sağlayıcıda video ücretsiz, sertifika ücretliyse kurs "ücretsiz" sayılır mı? Senin hedefin hangisini gerektiriyor?
2. Bir bağlantı `200` döndürdüğü halde neden yanlış olabilir?

## Kaynaklar

- [Orijinal paylaşım](https://www.linkedin.com/posts/ugur-eroglu_yapay-zeka-alan%C4%B1nda-10-harika-kurs-kurslar%C4%B1n-share-7439570966092918784-5_JN/) (sayfa açılmadı; içerik görselden alındı)
- [DeepLearning.AI üyelik](https://www.deeplearning.ai/membership)
- [AWS Skill Builder fiyatları](https://aws.amazon.com/training/digital/)
- [OpenAI Academy yardım sayfası](https://help.openai.com/en/articles/20001270-openai-academy-courses)
- [NVIDIA eğitim destek sayfası](https://www.nvidia.com/en-us/learn/training/support/)
