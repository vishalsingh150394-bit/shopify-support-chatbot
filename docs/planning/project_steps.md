# Project Steps (14 steps)

## Documents and their role

| Document | Role in the bot |
|---|---|
| SOP (`docs/sop/`) | Source of truth: policy statements, decision matrix, store values (Appendix A) |
| 4 Shopify help documents (`data/raw/shopify_help/`) | Platform rules. Parse into JSON and CSV. Merchant-facing: never shown directly to shoppers |
| FAQ starter (`data/raw/faq_starter.csv`) | Shopper-facing Q&A. Complete with store values, grow to 100-150 rows |
| Customer queries (`data/raw/customer_support_queries.csv`) | Test questions, intent examples, tone. Not a policy source |
| Sales dataset (`data/raw/shopify_sales_dataset.csv`) | Mock orders and the return analytics dashboard. Not part of the knowledge base |

## Steps

| Step | What | Documents used | Output | Owner | Shadow |
|---|---|---|---|---|---|
| 1 | Freeze scope and document inventory | SOP sections 1-3, 6 | Scope note and inventory | P1 | P5 |
| 2 | Shopify dev store and mock order data | Sales dataset | Dev store, test orders, `mock_orders.csv` | P4 | P3 |
| 3 | Parse rules from the four Shopify documents | 4 Shopify documents | `order_state_matrix.csv`, `return_cancellation_rules.json`, `liquid_variables.json` | P5 | P4 |
| 4 | Customer-facing knowledge base documents | SOP sections 5, 6, 8, Appendix A and B | 15-25 policy files | P1 | P5 |
| 5 | Complete the FAQ | FAQ starter, SOP Appendix A | `faq_final.csv` (English, Hindi, Hinglish) | P1 | P5 |
| 6 | Chunking, embeddings, vector database | Policy files, FAQ | Indexed vector store | P2 | P1 |
| 7 | Retrieval: baseline, hybrid, reranker | Vector store | Retrieval comparison | P2 | P1 |
| 8 | Shopify API integration | Dev store | `get_order_status()` tool | P4 | P3 |
| 9 | Router, decision logic and generation | Rules JSON, SOP sections 8-9 | End-to-end bot | P3 | P2 |
| 10 | Multilingual support | FAQ in 3 languages | Language-wise accuracy table | P3 | P2 |
| 11 | Test set (60-100 questions) | Customer queries, SOP, own questions | `test_set.csv` | P5 | P4 |
| 12 | Evaluation and ablation | Test set | Metrics, ablation table, error analysis | P5 | P4 |
| 13 | App and deployment | Working bot | Streamlit app deployed | P4 | P3 |
| 14 | Dashboard, report, presentation | Sales dataset, results | Dashboard, report, slides, README | P5 | P4 |

## SOP sections used in the knowledge base

| SOP section | Use |
|---|---|
| 5 Definitions | Yes, glossary |
| 6 Policy statements | Yes, core |
| 7 Procedure | No (merchant admin steps) |
| 8 Decision matrix | Yes, drives cancel and return decisions |
| 9 Escalation | Triggers yes, approval limits no |
| 10 Templates | Tone reference |
| 14 References | Yes, citations |
| Appendix A and B | Yes, store values and variable resolution |
| 4, 11, 12, 13, 15, 16 | No (internal) |

## Step details (short)

1. **Scope**: intents, boundaries, targets, inventory (done in the Step 1 note).
2. **Store and orders**: build a Shopify Partner dev store from the Dev Dashboard. Pick 30-50 orders from the sales data. Add email, order status, fulfillment status, delivery date and tracking. Native order CSV import is generally not available in Shopify, so create orders through the API or an app. Keep a `mock_orders.csv` as a backup.
3. **Rules parsing**: tables with code, prose with an LLM and a fixed JSON schema, then verify each rule against its source sentence. Keep `effective_date` for dated rules.
4. **Policy files**: one short markdown file per policy with real store values and metadata (category, language, source, last updated).
5. **FAQ**: replace generic answers with store values, add columns `language` and `store_value_source`, write Hindi and Hinglish versions.
6. **Indexing**: one FAQ pair per chunk, policy files by section (300-500 tokens), multilingual embeddings, Chroma.
7. **Retrieval**: dense baseline, then hybrid (BM25 plus dense), then reranker. Save metrics for every version.
8. **Shopify API**: token exchange from client id and secret, GraphQL orders query, verify order number and email, never reveal which one was wrong.
9. **Router and generation**: route to policy (RAG), order tool, escalation or out of scope. Decide cancel and return with rules, not with the LLM. Cite sources. Say so when information is missing.
10. **Multilingual**: reply in the shopper's language, same decision logic. Measure accuracy per language.
11. **Test set**: in-scope queries from the customer queries file, two questions per SOP policy and matrix row, unanswerable, adversarial, wrong-email and Hindi/Hinglish questions. Include expected answer and expected source.
12. **Evaluation**: Hit rate, MRR, Ragas (faithfulness, answer relevancy, context precision and recall), router accuracy, tool-call accuracy, hallucination and refusal rate, latency. Ablation table and error analysis.
13. **App**: Streamlit chat, sources expander, feedback buttons, deploy through GitHub and Streamlit Cloud.
14. **Dashboard and report**: return rate by category and country, payment method and ratings from the sales dataset. Report, slides, README, team contributions.
