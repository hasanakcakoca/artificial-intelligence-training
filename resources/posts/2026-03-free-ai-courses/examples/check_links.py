# Çalıştır: uv run check_links.py
"""Kurs adreslerini dener; HTTP durumunu ve yönlendirmeyi yazar."""
import urllib.error
import urllib.request

LINKS = [
    "https://anthropic.skilljar.com",
    "https://academy.claude.com",
    "https://grow.google/ai",
    "https://ai.meta.com/resources",
    "https://developer.nvidia.com/training",
    "https://learn.microsoft.com/training",
    "https://academy.openai.com",
    "https://skillsbuild.org",
    "https://skillbuilder.aws",
    "https://www.deeplearning.ai",
    "https://huggingface.co/learn",
]

for url in LINKS:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            final = response.geturl().rstrip("/")
            note = "" if final == url else f" -> {final}"
            print(f"{response.status} {url}{note}")
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"HATA {url}: {error}")
