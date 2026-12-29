"""Mini GPT'yi eğitir ve eğitim boyunca ürettiği metni gösterir.

Kendi metninle: uv run python labs/04-mini-gpt/train.py --file metnim.txt
"""

import argparse
from pathlib import Path

import torch
from torch.nn import functional as F

from corpus import build_corpus
from model import MiniGPT


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, help="eğitim metni (UTF-8)")
    parser.add_argument("--steps", type=int, default=1500)
    args = parser.parse_args()

    torch.manual_seed(0)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    text = args.file.read_text(encoding="utf-8") if args.file else build_corpus()
    chars = sorted(set(text))
    to_id = {c: i for i, c in enumerate(chars)}
    data = torch.tensor([to_id[c] for c in text], device=device)

    model = MiniGPT(len(chars)).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-3)
    params = sum(p.numel() for p in model.parameters())
    print(f"karakter çeşidi={len(chars)}  metin={len(text):,}  parametre={params:,}")

    def sample() -> str:
        start = torch.tensor([[to_id[text[0]]]], device=device)
        return "".join(chars[i] for i in model.generate(start, 120)[0].tolist())

    print(f"\n[eğitimden önce]\n{sample()}\n")
    for step in range(1, args.steps + 1):
        starts = torch.randint(len(data) - model.context - 1, (64,), device=device)
        window = starts[:, None] + torch.arange(model.context + 1, device=device)
        batch = data[window]
        x, y = batch[:, :-1], batch[:, 1:]  # hedef: bir sonraki karakter
        loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step % (args.steps // 5) == 0:
            print(f"[adım {step}  kayıp={loss.item():.3f}]\n{sample()}\n")


if __name__ == "__main__":
    main()
