"""Step 3-6 (owners: P1 data, P2 indexing)

Cleaning, chunking and indexing of the knowledge base.
Inputs : data/raw/ (FAQ csv, policy files built in Step 4, parsed rules from Step 3)
Outputs: data/processed/ and the vector store defined in config.yaml
"""
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Chunk:
    text: str
    source: str                    # document name, shown as a citation
    category: str = ""             # returns, shipping, payment, cancellation ...
    language: str = "en"
    last_updated: str = ""
    metadata: dict = field(default_factory=dict)


def clean_text(raw: str) -> str:
    """Remove carriage returns and repeated blank lines."""
    return "\n".join(line.rstrip() for line in raw.replace("\r", "").split("\n")).strip()


def split_by_headings(text: str, doc_name: str) -> list[Chunk]:
    """TODO (P1): split a policy file into sections and keep the section path as metadata."""
    raise NotImplementedError


def faq_to_chunks(csv_path: Path) -> list[Chunk]:
    """TODO (P1): one question-answer pair = one chunk. Keep language and category columns."""
    raise NotImplementedError


def build_index() -> None:
    """TODO (P2): embed all chunks with the model in config.yaml and store them in Chroma."""
    raise NotImplementedError


if __name__ == "__main__":
    build_index()
