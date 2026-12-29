"""Dokümanları okur ve anlamlı parçalara (chunk) böler."""

import re
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parents[2]
ARTIFACTS = PROJECT / "artifacts"
DEFAULT_SOURCE = PROJECT.parents[1] / "docs"  # eğitim dokümanlarının kendisi
SUFFIXES = {".md", ".txt", ".pdf"}


@dataclass
class Chunk:
    source: str
    title: str
    text: str


def read(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return "\n\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    return path.read_text(encoding="utf-8")


def split(text: str, source: str, max_chars: int = 1200) -> list[Chunk]:
    """Önce başlıklara, uzun bölümleri de paragraflara göre böler."""
    chunks: list[Chunk] = []
    for section in re.split(r"(?m)^(?=#{1,3} )", text):
        section = section.strip()
        if not section:
            continue
        title = section.splitlines()[0].lstrip("# ").strip()[:80]
        buffer = ""
        for paragraph in section.split("\n\n"):
            if buffer and len(buffer) + len(paragraph) > max_chars:
                chunks.append(Chunk(source, title, buffer.strip()))
                buffer = ""
            buffer += paragraph + "\n\n"
        # Çok uzun tek paragraf (ör. PDF sayfası) sabit boyda kesilir.
        for start in range(0, len(buffer.strip()), max_chars * 2):
            chunks.append(Chunk(source, title, buffer.strip()[start : start + max_chars * 2]))
    return chunks


def load(folder: Path = DEFAULT_SOURCE) -> list[Chunk]:
    files = sorted(p for p in folder.rglob("*") if p.suffix.lower() in SUFFIXES)
    return [c for p in files for c in split(read(p), p.relative_to(folder).as_posix())]
