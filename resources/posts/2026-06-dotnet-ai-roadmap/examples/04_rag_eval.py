"""RAG: üst veri filtresi, hibrit arama (RRF) ve arama kalitesi ölçümü (hit@k, MRR)."""

import importlib.util
import pathlib
import re

spec = importlib.util.spec_from_file_location("t", pathlib.Path(__file__).with_name("03_tokens_similarity.py"))


def load_helpers():
    """03 numaralı dosyadaki embed ve cosine fonksiyonlarını çıktısız yükler."""
    import contextlib
    import io

    module = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(module)
    return module.embed, module.cosine


# (kimlik, sürüm, metin)
DOCS = [
    ("iade-eski", 2024, "İade süresi teslimattan itibaren 30 gündür."),
    ("iade", 2026, "İade süresi teslimattan itibaren 14 gündür."),
    ("hijyen", 2026, "Açılmış kulaklıklar hijyen nedeniyle geri alınmaz."),
    ("kargo", 2026, "Kargolar iki iş günü içinde yola çıkar."),
    ("odeme", 2026, "Ücret iadesi karta beş iş günü içinde yapılır."),
    ("garanti", 2026, "Elektronik ürünler iki yıl garantilidir. Arıza kodu G-77."),
]
# (soru, doğru belge)
TESTS = [
    ("Kaç gün içinde iade edebilirim?", "iade"),
    ("Kullandığım kulaklığı geri verebilir miyim?", "hijyen"),
    ("Siparişim ne zaman gönderilir?", "kargo"),
    ("Param ne zaman hesabıma döner?", "odeme"),
    ("G-77 nedir?", "garanti"),
]


def words(text):
    return set(re.findall(r"[\w-]+", text.replace("İ", "i").lower()))


def keyword_rank(query, docs):
    score = {i: len(words(query) & words(d[2])) for i, d in enumerate(docs)}
    return sorted((i for i in score if score[i]), key=lambda i: -score[i])


def rrf(*rankings, k=60):
    score = {}
    for ranking in rankings:
        for rank, i in enumerate(ranking, 1):
            score[i] = score.get(i, 0) + 1 / (k + rank)
    return sorted(score, key=lambda i: -score[i])


def evaluate(name, search, docs):
    hits1 = hits3 = 0
    mrr = 0.0
    for question, expected in TESTS:
        ids = [docs[i][0] for i in search(question)]
        rank = ids.index(expected) + 1 if expected in ids else 0
        hits1 += rank == 1
        hits3 += 0 < rank <= 3
        mrr += 1 / rank if rank else 0
    n = len(TESTS)
    print(f"  {name:10} hit@1={hits1}/{n}  hit@3={hits3}/{n}  MRR={mrr / n:.2f}")


if __name__ == "__main__":
    embed, cosine = load_helpers()
    for label, docs in [
        ("Filtresiz (eski sürüm dahil)", DOCS),
        ("Yalnız güncel sürüm", [d for d in DOCS if d[1] == 2026]),
    ]:
        vectors = embed([d[2] for d in docs])["embeddings"]

        def semantic(q):
            v = embed([q])["embeddings"][0]
            return sorted(range(len(docs)), key=lambda i: -cosine(v, vectors[i]))

        print(f"\n{label}:")
        evaluate("anahtar", lambda q: keyword_rank(q, docs), docs)
        evaluate("anlamsal", semantic, docs)
        evaluate("hibrit", lambda q: rrf(keyword_rank(q, docs), semantic(q)), docs)
        top = docs[semantic(TESTS[0][0])[0]]
        print(f"  '{TESTS[0][0]}' için ilk sonuç: [{top[0]} {top[1]}] {top[2]}")
