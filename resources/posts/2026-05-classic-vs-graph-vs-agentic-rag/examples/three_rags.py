"""Aynı veri üzerinde klasik, graf ve ajan tarzı RAG. Ollama'da bge-m3 gerekir.

LLM çağrısı yoktur: yalnız 'modele hangi bilgi giderdi' gösterilir.
Ajan bölümünde kararı model yerine basit kurallar verir.
"""

import json
import math
import urllib.request

DOCS = [
    "Acme Elektronik, pil modülü PM-7 tedarikini iki hafta geciktirdi.",
    "PM-7 pil modülü Nova kulaklıkta kullanılır.",
    "PM-7 pil modülü Terra hoparlörde kullanılır.",
    "Sipariş S-101 bir Nova kulaklık içerir.",
    "Sipariş S-102 bir Orion klavye içerir.",
    "Sipariş S-103 bir Terra hoparlör içerir.",
    "İade süresi teslimattan itibaren 14 gündür.",
    "Tedarik gecikmelerinde müşteriye e-posta ile bilgi verilir.",
]
# (özne, ilişki, nesne): gerçek GraphRAG'da bunları model metinden çıkarır
GRAPH = [
    ("Acme", "geciktirdi", "PM-7"),
    ("PM-7", "kullanılır", "Nova"),
    ("PM-7", "kullanılır", "Terra"),
    ("Nova", "siparişte", "S-101"),
    ("Orion", "siparişte", "S-102"),
    ("Terra", "siparişte", "S-103"),
]
QUESTION = "Acme'nin gecikmesinden hangi siparişler etkilenir?"


def embed(texts):
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed",
        json.dumps({"model": "bge-m3", "input": texts}).encode(),
        {"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)["embeddings"]


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


VECTORS = embed(DOCS)


def search(query, k):
    q = embed([query])[0]
    return sorted(range(len(DOCS)), key=lambda i: -cosine(q, VECTORS[i]))[:k]


def walk(start):
    """Graf: başlangıçtan ulaşılabilen bütün yolları döndürür."""
    paths = []
    for subject, _, obj in GRAPH:
        if subject == start:
            rest = walk(obj)
            paths += [[subject] + p for p in rest] if rest else [[subject, obj]]
    return paths


def agentic(max_steps=8):
    """Bul, eksik halkayı fark et, yeni sorgu üret; yeni bilgi kalmayınca dur."""
    queue, seen, found, steps = ["Acme"], set(), [], 0
    while queue and steps < max_steps:
        term = queue.pop(0)
        steps += 1
        for i in search(f"{term} hangi ürün veya siparişle ilgili?", 4):
            text = DOCS[i]
            if term.lower() not in text.lower() or i in seen:
                continue
            seen.add(i)
            found.append(i)
            queue += [w for w in ("PM-7", "Nova", "Terra") if w in text and w != term]
    return found, steps


expected = {"S-101", "S-103"}


def report(name, context):
    orders = {o for o in ("S-101", "S-102", "S-103") if o in context}
    print(f"  bulunan siparişler: {sorted(orders)}  beklenenlerin hepsi var mı: {expected <= orders}")


print(f"Soru: {QUESTION}\n\nKlasik (top-3):")
top = search(QUESTION, 3)
for i in top:
    print(f"  - {DOCS[i]}")
report("klasik", " ".join(DOCS[i] for i in top))

print("\nGraf:")
paths = walk("Acme")
for p in paths:
    print("  - " + " -> ".join(p))
report("graf", " ".join(" ".join(p) for p in paths))

print("\nAjan tarzı:")
found, steps = agentic()
for i in found:
    print(f"  - {DOCS[i]}")
print(f"  arama sayısı: {steps}")
report("ajan", " ".join(DOCS[i] for i in found))
