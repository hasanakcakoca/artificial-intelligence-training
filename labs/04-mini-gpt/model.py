"""Küçük bir GPT: karakter düzeyinde, maskeli self-attention'lı transformer."""

import torch
from torch import nn
from torch.nn import functional as F


class SelfAttention(nn.Module):
    """Her karakter, kendinden önceki karakterlerin hangisine bakacağını öğrenir."""

    def __init__(self, dim: int, heads: int):
        super().__init__()
        self.heads = heads
        self.qkv = nn.Linear(dim, 3 * dim)
        self.out = nn.Linear(dim, dim)

    def forward(self, x):
        batch, length, dim = x.shape
        q, k, v = (
            part.view(batch, length, self.heads, dim // self.heads).transpose(1, 2)
            for part in self.qkv(x).chunk(3, dim=-1)
        )
        # softmax(q·k / √d) · v ; is_causal=True geleceği görmeyi engeller
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.out(y.transpose(1, 2).reshape(batch, length, dim))


class Block(nn.Module):
    def __init__(self, dim: int, heads: int):
        super().__init__()
        self.norm1 = nn.LayerNorm(dim)
        self.attention = SelfAttention(dim, heads)
        self.norm2 = nn.LayerNorm(dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))

    def forward(self, x):
        x = x + self.attention(self.norm1(x))
        return x + self.mlp(self.norm2(x))


class MiniGPT(nn.Module):
    def __init__(
        self, vocab: int, context: int = 64, dim: int = 96, heads: int = 4, layers: int = 3
    ):
        super().__init__()
        self.context = context
        self.token = nn.Embedding(vocab, dim)
        self.position = nn.Embedding(context, dim)
        self.blocks = nn.Sequential(*[Block(dim, heads) for _ in range(layers)])
        self.norm = nn.LayerNorm(dim)
        self.head = nn.Linear(dim, vocab)

    def forward(self, ids):
        positions = torch.arange(ids.shape[1], device=ids.device)
        x = self.token(ids) + self.position(positions)
        return self.head(self.norm(self.blocks(x)))

    @torch.no_grad()
    def generate(self, ids, new_tokens: int, temperature: float = 0.8):
        for _ in range(new_tokens):
            logits = self(ids[:, -self.context :])[:, -1] / temperature
            next_id = torch.multinomial(logits.softmax(dim=-1), 1)
            ids = torch.cat([ids, next_id], dim=1)
        return ids
