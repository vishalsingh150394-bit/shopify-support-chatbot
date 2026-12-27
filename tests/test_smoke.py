from src.retrieval import hit_rate_at_k


def test_hit_rate_at_k():
    results = [["a", "b"], ["c", "d"]]
    expected = ["b", "x"]
    assert hit_rate_at_k(results, expected, k=2) == 0.5
