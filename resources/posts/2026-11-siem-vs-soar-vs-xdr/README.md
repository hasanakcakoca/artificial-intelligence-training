---
title: SIEM, SOAR ve XDR Karşılaştırması
original_title: SIEM vs SOAR vs XDR
type: post
platform: linkedin
shared_by: Excellog.Biz
author: Excellog.Biz
source_id: "7524100323431608320"
source_url: https://www.linkedin.com/posts/cybersecurity-siem-soar-share-7524100323431608320-hsxz/
published_at: 2026-11
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [security, siem, soar, xdr, incident-response]
status: draft
---

# SIEM, SOAR ve XDR

## Kısa özet

Üçü de güvenlik ekibinin (SOC) aracıdır: **SIEM** kayıtları toplayıp şüpheliyi bulur, **SOAR** verilecek tepkiyi otomatikleştirir, **XDR** farklı alanlardaki sinyalleri tek olayda birleştirip müdahale eder. Ürünlerde yetenekler sık sık çakışır.

Görsel (yalnızca yerelde): [source.png](source.png)

## Karşılaştırma

| | SIEM | SOAR | XDR |
|---|------|------|-----|
| Açılımı | Security Information and Event Management | Security Orchestration, Automation and Response | Extended Detection and Response |
| Soru | Ne oldu? | Şimdi ne yapılacak? | Parçalar aynı saldırıya mı ait? |
| Girdi | Her kaynaktan log | Uyarılar ve bildirimler | Uç nokta, kimlik, e-posta, bulut sinyalleri |
| Çıktı | Uyarı ve arama | Playbook ile yapılan işlemler | Birleştirilmiş olay ve müdahale |
| Güçlü yanı | Geniş kapsam, geçmişe dönük inceleme | Tekrarlı işi hızlandırır | Hazır ilişkilendirme |
| Zayıf yanı | Kural ayarı ve log maliyeti | Kötü süreci de otomatikleştirir | Desteklenen ürün ve kaynaklarla sınırlı |

## Birlikte nasıl çalışır?

```mermaid
flowchart LR
  L[Loglar] --> S[SIEM]
  E[Uç nokta, kimlik, e-posta] --> X[XDR]
  S -- uyarı --> O[SOAR]
  X -- olay --> O
  O --> A{Riskli işlem mi?}
  A -- Evet --> H[Analist onayı] --> R[Müdahale]
  A -- Hayır --> R
```

## Senaryo: oltalama (phishing) sonrası hesap ele geçirme

| Adım | Olan | Kim ne yapar? |
|------|------|---------------|
| 1 | Çalışan sahte e-postadaki bağlantıda parolasını girer | XDR: e-posta sinyali |
| 2 | Başka bir ülkeden başarısız girişler, ardından başarılı giriş | SIEM: kural uyarı üretir |
| 3 | Aynı hesapla bilgisayarda şüpheli işlem | XDR: üçünü tek olayda birleştirir |
| 4 | IP ve bağlantı itibarı sorgulanır, kayıt açılır | SOAR: otomatik |
| 5 | Oturumlar kapatılır, cihaz yalıtılır | SOAR veya XDR: **analist onayıyla** |

## Deneme: basit bir SIEM kuralı

"Aynı IP'den en az 3 başarısız girişten sonra başarılı giriş" kuralı:

```python
from collections import defaultdict

EVENTS = [
    ("09:00", "ayse", "203.0.113.7", "fail"),
    ("09:01", "ayse", "203.0.113.7", "fail"),
    ("09:02", "ayse", "203.0.113.7", "fail"),
    ("09:03", "ayse", "203.0.113.7", "success"),
    ("09:05", "mehmet", "198.51.100.4", "fail"),
    ("09:06", "mehmet", "198.51.100.4", "success"),
]

failures = defaultdict(int)
for time, user, ip, result in EVENTS:
    key = (user, ip)
    if result == "fail":
        failures[key] += 1
    else:
        if failures[key] >= 3:
            print(f"UYARI {time}: {user} hesabı, {ip}, {failures[key]} başarısız denemeden sonra giriş")
        failures[key] = 0
```

Yalnızca `ayse` için uyarı verir; `mehmet` parolasını bir kez yanlış yazmıştır. Gerçek kurallarda zaman penceresi de gerekir. IP adresleri belgeleme için ayrılmış örnek adreslerdir.

## Playbook örneği (SOAR)

```text
Tetikleyici: oltalama bildirimi
1. Gönderen, bağlantı ve ek özetini itibar servisinde sorgula
2. Aynı e-postayı alan diğer kullanıcıları bul
3. Zararlıysa: e-postayı karantinaya al
4. Tıklayan varsa: analiste onay sor → oturumları kapat, parolayı sıfırlat
5. Yapılanları olay kaydına yaz
```

## Yapay zeka ile bağlantısı

SOAR playbook'u sabit adımlı bir akıştır. Bir ajan eklenirse uyarıyı özetleyebilir veya sonraki adımı önerebilir. [Ajan Yığını](../2026-12-modern-ai-agent-stack/README.md) kaydındaki ilkeler burada da geçerlidir: dar yetki, riskli işte insan onayı, kayıt tutma. Oltalama e-postasının metni saldırgandan geldiği için ajanı yönlendirmeye çalışan talimat içerebilir (prompt injection).

## Sık hatalar

- SIEM'e her logu toplayıp kural yazmamak veya yanlış pozitifleri ayarlamamak.
- Onay adımı olmadan hesap kapatan ya da cihaz yalıtan otomasyon.
- XDR alınca bütün kaynakların kapsandığını varsaymak.

## Best practice

| Yap | Yapma |
|-----|-------|
| Az sayıda iyi ayarlı kuralla başla | Bütün logu toplayıp kural yazmamak |
| Yıkıcı müdahalede analist onayı iste | Otomatik hesap kapatmayı denemeden açmak |
| Playbook'u tatbikatla dene | İlk denemeyi gerçek olayda yapmak |

**Kontrol listesi**

- [ ] Kritik log kaynaklarının geldiği doğrulanıyor
- [ ] Yanlış pozitif oranı izleniyor
- [ ] Yapılan müdahale geri alınabiliyor

## Kendini dene

1. Yukarıdaki kurala 10 dakikalık zaman penceresi ekle.
2. "Bir yıl önce bu IP bize bağlandı mı?" sorusu hangi aracın işi?
3. Hangi müdahaleler onaysız yapılabilir, hangileri yapılmamalı?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| SIEM | 2005 | W | ✅ güncel | Terim yılı |
| SOAR | bilinmiyor | G | ❔ doğrulanamadı | Terimin yılı için kaynak doğrulanamadı |
| XDR | 2018 | W | ✅ güncel | Terim yılı |
| OWASP LLM Top 10 | 2026 | R | ✅ güncel | 2026 listesi yayımda; 2025 ve öncesiyle yetinme |

**Bugün için best practice:** Ürünler birleşiyor; kategori adına değil ihtiyaç duyduğun yeteneğe göre seç (G).

## Kaynaklar

Açıklamalar genel bilgiye dayanır, üretici veya standart belgeleriyle karşılaştırılmadı (`status: draft`).

- [Orijinal paylaşım](https://www.linkedin.com/posts/cybersecurity-siem-soar-share-7524100323431608320-hsxz/)
