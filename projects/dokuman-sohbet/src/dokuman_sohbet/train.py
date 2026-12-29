"""İndeks oluşturur. RAG'de model eğitilmez; dokümanlar vektöre çevrilir.

Kendi klasörün: uv run python -m dokuman_sohbet.train C:/yol/dokumanlar
"""

import json
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np

from dokuman_sohbet.data import ARTIFACTS, DEFAULT_SOURCE, load
from ortak.ollama import embed


def build_index(folder: Path) -> int:
    chunks = load(folder)
    if not chunks:
        raise ValueError(f"{folder} içinde .md, .txt veya .pdf bulunamadı")
    vectors = embed([f"{c.title}\n{c.text}" for c in chunks])
    ARTIFACTS.mkdir(exist_ok=True)
    np.save(ARTIFACTS / "vectors.npy", vectors)
    rows = [asdict(c) for c in chunks]
    (ARTIFACTS / "chunks.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    return len(chunks)


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    print(f"{build_index(folder)} parça indekslendi: {folder}")


if __name__ == "__main__":
    main()
