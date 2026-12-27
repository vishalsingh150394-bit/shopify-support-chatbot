# Contributing Guide

## Roles
Each module has an **owner** and a **shadow** (see README). The shadow reviews every pull request on the owner's
module and must be able to run and explain it.

## Branches
- `main`: always working. No direct pushes.
- Work branches: `p1/knowledge-base`, `p2/retrieval`, `p3/router`, `p4/shopify-client`, `p5/evaluation`
  (add a short suffix for sub-tasks, for example `p2/retrieval-reranker`).

## Pull requests
1. Open a PR from your branch to `main` using the PR template.
2. The **shadow** reviews and approves. Nobody merges their own PR.
3. Keep PRs small (one step or one feature) and link the GitHub issue.

## Commits
Short, clear messages: `Add FAQ chunking`, `Fix order email check`. One idea per commit.

## Secrets
- Never commit `.env`, API keys, Shopify client secrets or access tokens.
- If a secret is pushed by mistake, rotate (regenerate) it immediately. Deleting the file is not enough.

## Data
- Do not edit files in `data/raw/`. Put cleaned or generated files in `data/processed/`.
- Only dummy or synthetic customer data. Never real customer data.

## Notebooks
Clear all outputs before committing, and keep reusable code in `src/`.

## Config
All settings live in `config.yaml`. Do not hard-code chunk sizes, model names or k values in code.

## Interfaces (agreed contracts)
- `retrieve(query: str, k: int) -> list[Chunk]` in `src/retrieval.py`
- `answer(query: str, session: dict) -> Answer` in `src/generation.py`
- `get_order_status(order_number: str, email: str) -> dict` in `src/shopify_client.py`
Change an interface only after telling the whole team.
