"""PDF'ten çıkmış gibi görünen metni temizler ve örtüşmeli parçalara böler."""

import re

HAM = """İADE POLİTİKASI
Sayfa 1 / 2

Ürünler teslim tari-
hinden itibaren   14 gün içinde iade edilebilir.

Sayfa 2 / 2

Açılmış kulaklıklar hijyen nedeniyle iade alınmaz."""


def temizle(metin):
    metin = re.sub(r"(?m)^Sayfa \d+ / \d+$", "", metin)   # sayfa numarası
    metin = re.sub(r"-\n(?=[a-zçğıöşü])", "", metin)      # satır sonunda bölünen kelime
    metin = re.sub(r"(?<!\n)\n(?!\n)", " ", metin)        # paragraf içi satır sonu
    metin = re.sub(r"[ \t]+", " ", metin)
    return re.sub(r"\n\s*\n+", "\n\n", metin).strip()


def parcala(metin, boy=12, ortusme=4):
    """Kelime sayısına göre böler; komşu parçalar 'ortusme' kadar kelime paylaşır."""
    kelimeler = metin.split()
    adim = boy - ortusme
    return [" ".join(kelimeler[i : i + boy]) for i in range(0, max(len(kelimeler) - ortusme, 1), adim)]


if __name__ == "__main__":
    temiz = temizle(HAM)
    print(temiz)
    print("---")
    for no, parca in enumerate(parcala(temiz), 1):
        print(f"{no}. {parca}")
