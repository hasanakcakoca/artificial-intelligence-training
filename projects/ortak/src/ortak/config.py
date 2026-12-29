"""Ayarlar: kök klasördeki .env dosyasından, yoksa varsayılanlardan okunur."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[4]
load_dotenv(ROOT / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen3:8b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "bge-m3")
VISION_MODEL = os.getenv("VISION_MODEL", "qwen2.5vl:7b")
