"""Step 11-12 (owner: P5, shadow: P4)

Runs the test set through the bot and computes retrieval, generation and system metrics.
Test set columns (data/eval/test_set.csv):
    id, language, intent, question, expected_answer, expected_source, answerable, needs_order_lookup
"""
import pandas as pd
from .config import CFG


def load_test_set() -> pd.DataFrame:
    return pd.read_csv(CFG["evaluation"]["test_set_path"])


def run_bot_on_test_set(df: pd.DataFrame) -> pd.DataFrame:
    """TODO (P5): call generation.answer() for each row and store answer, sources, latency."""
    raise NotImplementedError


def ragas_scores(results: pd.DataFrame) -> dict:
    """TODO (P5): faithfulness, answer relevancy, context precision and recall (Ragas)."""
    raise NotImplementedError


def ablation_table(runs: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """TODO (P5): one row per configuration (dense, hybrid, reranker, ...) with all metrics."""
    raise NotImplementedError
