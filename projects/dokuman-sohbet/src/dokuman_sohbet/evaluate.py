"""Arama kalitesi: doğru doküman ilk k sonuçta geliyor mu? (hit@k)"""

from dokuman_sohbet.predict import retrieve

# (soru, cevabı içeren doküman adının parçası)
QUESTIONS = [
    ("Model eğitim verisini ezberlerse buna ne denir?", "overfitting"),
    ("Ağırlıklar hataya göre nasıl güncellenir?", "gradient"),
    ("Metin modele verilmeden önce nasıl parçalanır?", "token"),
    ("Anlamca yakın cümleler sayılarla nasıl temsil edilir?", "embedding"),
    ("Bir kelime cümledeki diğer kelimelere nasıl dikkat eder?", "attention"),
    ("Modeli yeniden eğitmeden kendi dokümanlarımı nasıl kullandırırım?", "rag"),
    ("Kesinlik ve duyarlılık arasındaki fark nedir?", "metrik"),
    ("React neden Python servisine doğrudan bağlanmıyor?", "mimari"),
]


def main() -> None:
    for k in (1, 3):
        hits = 0
        for question, expected in QUESTIONS:
            found = any(expected in s["source"].lower() for s in retrieve(question, k))
            hits += found
            if not found:
                print(f"  kaçan (k={k}): {question}")
        print(f"hit@{k}: {hits}/{len(QUESTIONS)}")


if __name__ == "__main__":
    main()
