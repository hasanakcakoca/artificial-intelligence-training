"""Metni modelin anladığı sayılara çevirir.

DİKKAT: Aynı adımlar csharp/Tokenizer.cs ve rust/src/tokenizer.rs içinde de var.
Birini değiştirirsen üçünü de değiştir.
"""

ALLOWED = set("abcçdefgğhıijklmnoöpqrsştuüvwxyz0123456789")
MAX_LENGTH = 64


def normalize(text: str) -> str:
    # 1) Türkçe I/İ: dillerin varsayılan küçük harf kuralı bunu yanlış yapar.
    text = text.replace("İ", "i").replace("I", "ı").lower()
    # 2) İzin verilmeyen her karakter boşluk olur, boşluklar teke iner.
    return " ".join("".join(c if c in ALLOWED else " " for c in text).split())


def trigrams(text: str) -> list[str]:
    """'kazak' -> ' ka', 'kaz', 'aza', 'zak', 'ak '"""
    padded = f" {normalize(text)} "
    return [padded[i : i + 3] for i in range(len(padded) - 2)]


def encode(text: str, vocab: dict[str, int]) -> list[int]:
    """Bilinen parçaların numaraları; sabit uzunluğa 0 ile tamamlanır."""
    ids = [vocab[g] for g in trigrams(text) if g in vocab][:MAX_LENGTH]
    return ids + [0] * (MAX_LENGTH - len(ids))
