"""Yerel Ollama sunucusu için küçük istemci."""

import base64

import httpx
import numpy as np

from ortak import config


class OllamaError(RuntimeError):
    pass


def _post(path: str, payload: dict) -> dict:
    try:
        response = httpx.post(f"{config.OLLAMA_URL}{path}", json=payload, timeout=600)
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        raise OllamaError(f"Ollama hatası: {error.response.text}") from error
    except httpx.HTTPError as error:
        raise OllamaError(f"Ollama'ya ulaşılamadı ({config.OLLAMA_URL}): {error}") from error
    return response.json()


def embed(texts: list[str], batch_size: int = 64) -> np.ndarray:
    """Metinleri birim uzunlukta vektörlere çevirir (satır başına bir metin)."""
    vectors: list[list[float]] = []
    for start in range(0, len(texts), batch_size):
        payload = {"model": config.EMBED_MODEL, "input": texts[start : start + batch_size]}
        vectors.extend(_post("/api/embed", payload)["embeddings"])
    matrix = np.array(vectors, dtype=np.float32)
    return matrix / np.linalg.norm(matrix, axis=1, keepdims=True)


def chat(
    prompt: str,
    *,
    system: str = "",
    model: str | None = None,
    image: bytes | None = None,
    schema: dict | None = None,
) -> str:
    """Tek soruluk sohbet. `schema` verilirse cevap o JSON yapısına zorlanır."""
    model = model or config.CHAT_MODEL
    user: dict = {"role": "user", "content": prompt}
    if image is not None:
        user["images"] = [base64.b64encode(image).decode()]
    messages = ([{"role": "system", "content": system}] if system else []) + [user]
    payload: dict = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0, "num_ctx": 8192},
    }
    if model.startswith("qwen3"):
        payload["think"] = False  # uzun "düşünme" metnini kapat
    if schema is not None:
        payload["format"] = schema
    return _post("/api/chat", payload)["message"]["content"]
