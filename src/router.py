"""Step 9 (owner: P3, shadow: P2)

Routes each message to one of: policy question (RAG), order tool, escalation, out of scope.
Decision logic for cancel and return follows the SOP (sections 6 and 8) and the parsed rules in
data/processed/ - not the LLM's guess.
"""
from enum import Enum


class Intent(str, Enum):
    POLICY = "policy"
    ORDER_STATUS = "order_status"
    CANCEL = "cancel"
    RETURN = "return"
    REFUND_STATUS = "refund_status"
    DAMAGED_ITEM = "damaged_item"
    HUMAN = "human"
    OUT_OF_SCOPE = "out_of_scope"


def classify_intent(message: str) -> Intent:
    """TODO (P3): LLM or classifier with few-shot examples (use data/raw/customer_support_queries.csv)."""
    raise NotImplementedError


def can_cancel(order: dict, rules: dict) -> dict:
    """TODO (P3): apply the cancellation matrix. Return {"decision": ..., "reason": ..., "escalate": bool}."""
    raise NotImplementedError


def return_window_end(order: dict, item: dict, rules: dict):
    """TODO (P3): default window, override (shortest wins), start rule, weekend extension, final sale."""
    raise NotImplementedError
