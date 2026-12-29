import numpy as np

from dokuman_sohbet.data import split
from dokuman_sohbet.predict import top_k


def test_split_uses_headings():
    chunks = split("# Bir\n\nmetin\n\n## İki\n\nbaşka", "a.md")
    assert [c.title for c in chunks] == ["Bir", "İki"]


def test_long_text_is_cut():
    assert max(len(c.text) for c in split("x" * 10_000, "a.txt", max_chars=1000)) <= 2000


def test_top_k_orders_by_similarity():
    vectors = np.array([[1.0, 0.0], [0.0, 1.0], [0.8, 0.6]])
    assert [i for i, _ in top_k(np.array([1.0, 0.0]), vectors, 2)] == [0, 2]
