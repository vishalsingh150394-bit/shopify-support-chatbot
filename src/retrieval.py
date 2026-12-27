"""Step 7 (owner: P2, shadow: P1)

Contract used by the rest of the team:
    retrieve(query, k) -> list[Chunk]
Start with dense search, then add BM25 hybrid and a reranker. Switch modes in config.yaml.
"""
from .ingest import Chunk
from .config import CFG


def retrieve(query: str, k: int | None = None) -> list[Chunk]:
    """TODO (P2): return the top-k chunks. Mode comes from CFG['retrieval']['mode']."""
    k = k or CFG["retrieval"]["top_k"]
    raise NotImplementedError


def hit_rate_at_k(results: list[list[str]], expected: list[str], k: int) -> float:
    """Share of questions where the expected source is among the top-k results."""
    hits = sum(1 for got, want in zip(results, expected) if want in got[:k])
    return hits / max(len(expected), 1)
