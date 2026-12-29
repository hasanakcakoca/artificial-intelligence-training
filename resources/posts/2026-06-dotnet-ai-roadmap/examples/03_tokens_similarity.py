"""AI temelleri: token sayısı ve anlamsal benzerlik. Ollama'da bge-m3 gerekir."""

import json
import math
import urllib.request


def embed(texts):
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed",
        json.dumps({"model": "bge-m3", "input": texts}).encode(),
        {"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


print("Token sayısı (bge-m3 sayacı; her modelin sayacı farklıdır):")
for text in ["I want to return my order.", "Siparişimi iade etmek istiyorum."]:
    print(f"  {embed([text])['prompt_eval_count']:>3} token  {len(text):>3} karakter  {text}")

query = "Paramı geri almak istiyorum"
others = ["İade ve ücret iadesi koşulları", "Kargo teslimat süreleri", "Refund policy"]
vectors = embed([query, *others])["embeddings"]
print(f"\nSorgu: {query}  (vektör boyutu {len(vectors[0])})")
for text, vector in sorted(zip(others, vectors[1:]), key=lambda p: -cosine(vectors[0], p[1])):
    print(f"  {cosine(vectors[0], vector):.3f}  {text}")
