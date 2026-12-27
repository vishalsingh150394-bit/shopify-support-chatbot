"""Step 9-10 (owner: P3, shadow: P2)

Contract used by the app and the evaluation code:
    answer(query, session) -> Answer
Rules for the prompt: answer only from retrieved context or tool data, cite the source, say when
information is missing and offer a human agent, never promise a refund method or date, reply in the
shopper's language.
"""
from dataclasses import dataclass, field


@dataclass
class Answer:
    text: str
    intent: str = ""
    sources: list[str] = field(default_factory=list)
    escalated: bool = False
    language: str = "en"


SYSTEM_PROMPT = """You are the customer support assistant of an online store.
Answer only from the provided context and order data. Cite the source policy.
If the information is not available, say so and offer to connect the shopper with a human agent.
Never promise a refund method, amount or date unless the context states it.
You are read-only: you cannot cancel, refund or change orders.
Reply in the language of the shopper."""


def answer(query: str, session: dict) -> Answer:
    """TODO (P3): classify intent, retrieve or call the order tool, generate, apply guardrails."""
    raise NotImplementedError
