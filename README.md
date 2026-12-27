# Shopify Customer Support Chatbot (RAG + Live Order Lookup)

A multilingual (English, Hindi, Hinglish) shopper-facing customer support chatbot for a Shopify store.
It answers policy questions from the store's own documents (RAG), checks order status through the
Shopify Admin API, applies the store's cancellation and return rules, and hands over to a human agent
when it cannot or should not decide. The project includes a full evaluation of retrieval, answer quality
and order lookup.

> Course project: IIT Roorkee, Advanced Data Analytics and Gen AI program. Group project (5 members).

## What the bot does

| Intent | Handled by | Data source |
|---|---|---|
| Policy question (returns, shipping, payment) | RAG | Policy files, FAQ |
| Order status and tracking | Order tool | Shopify API |
| Cancel request | Decision rules + order tool | Rules JSON, Shopify API |
| Return request | Decision rules + order tool | Rules JSON, Shopify API, policy |
| Refund status | Order tool + policy | Shopify API, policy |
| Damaged or wrong item | RAG + handoff | FAQ, SOP |
| Human request | Escalation rules | SOP section 9 |

The bot is **read-only**: it never cancels, refunds or edits orders. Full scope: `docs/planning/Step1_Scope_and_Document_Inventory.docx`.

## Repository structure

```
shopify-support-chatbot/
├── README.md
├── CONTRIBUTING.md            <- branching, PR and review rules (read this first)
├── config.yaml                <- all settings in one place (chunk size, models, k)
├── requirements.txt
├── .env.example               <- copy to .env and fill in your own keys (never commit .env)
├── app.py                     <- Streamlit app (Step 13)
├── docs/
│   ├── sop/                   <- company-style SOP (policy source of truth)
│   └── planning/              <- scope note, team plan, 14-step guide, issue list
├── data/
│   ├── README.md              <- data dictionary: what each file is and where it is used
│   ├── raw/                   <- original documents and datasets (do not edit)
│   ├── processed/             <- cleaned and parsed files created by code
│   └── eval/                  <- test set and evaluation results
├── src/
│   ├── config.py              <- loads config.yaml and .env
│   ├── ingest.py              <- cleaning, chunking, indexing   (P1, P2)
│   ├── retrieval.py           <- vector, BM25 hybrid, reranker  (P2)
│   ├── router.py              <- intent routing and SOP rules   (P3)
│   ├── generation.py          <- prompt, LLM, guardrails        (P3)
│   ├── shopify_client.py      <- Shopify API token and orders   (P4)
│   └── evaluation.py          <- metrics and ablation           (P5)
├── notebooks/                 <- experiments (clear outputs before committing)
└── tests/                     <- unit tests
```

## Quick start

```bash
git clone <repo-url>
cd shopify-support-chatbot
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # then add your own keys
```

Run the app (after Step 13): `streamlit run app.py`

## Team and ownership

Every module has an **owner** and a **shadow**. The shadow reviews the owner's pull requests and must be able
to explain and run that module. Details in `docs/planning/team_plan.md`.

| Member | Name | Module owned | Shadow of |
|---|---|---|---|
| P1 | [name] | Data and Knowledge Base | P2 |
| P2 | [name] | Retrieval | P3 |
| P3 | [name] | LLM, router and guardrails | P4 |
| P4 | [name] | Shopify integration and app | P5 |
| P5 | [name] | Evaluation and reporting | P1 |

## Project steps and status

Full guide: `docs/planning/project_steps.md`. Issue texts: `docs/planning/github_issues.md`.

- [ ] 1. Scope and document inventory
- [ ] 2. Shopify dev store and mock order data
- [ ] 3. Parse rules from the four Shopify documents
- [ ] 4. Build customer-facing knowledge base documents
- [ ] 5. Complete the FAQ file
- [ ] 6. Chunking, embeddings and vector database
- [ ] 7. Retrieval: baseline, hybrid, reranker
- [ ] 8. Shopify API integration
- [ ] 9. Router, decision logic and generation
- [ ] 10. Multilingual support
- [ ] 11. Test set
- [ ] 12. Evaluation and ablation
- [ ] 13. App and deployment
- [ ] 14. Dashboard, report and presentation

## Data and licensing notes

- `data/raw/shopify_help/` holds Shopify Help Center text used as **reference** for platform rules. The content belongs to
  Shopify: cite it in the report and do not republish it. Keep this repository private.
- The sales dataset looks synthetic and has no email, order status or delivery date: use it for demos and the
  dashboard only.
- All store values in the SOP (ShopEasy) are **dummy data**.
- Never commit real customer data, API keys, client secrets or access tokens.

## Team contributions (fill in at the end)

| Member | Contribution |
|---|---|
| P1 | |
| P2 | |
| P3 | |
| P4 | |
| P5 | |
