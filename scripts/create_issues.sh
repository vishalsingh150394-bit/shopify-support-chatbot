#!/usr/bin/env bash
# Creates the 14 step issues with the GitHub CLI (https://cli.github.com).
# Usage: gh auth login   then   bash scripts/create_issues.sh
set -e

gh issue create --title 'Step 1: Scope and document inventory' --body 'Owner: P1 | Shadow: P5 | Due: Day 1-2

Goal: Freeze scope, intents, targets and the document inventory.

Deliverables:
- [ ] Step 1 note finalised (docs/planning)
- [ ] Targets and tool decisions confirmed by all five
- [ ] Repo, folders and config.yaml exist
- [ ] Each member submitted 10 test questions

Definition of done: All five members approved scope; everyone can run the starter notebook.'
gh issue create --title 'Step 2: Shopify dev store and mock order data' --body 'Owner: P4 | Shadow: P3 | Due: Day 2-3

Goal: Create the dev store, add products and 30-50 test orders with email, status and tracking. Build a mock orders file as backup.

Deliverables:
- [ ] Dev store with test orders
- [ ] data/processed/mock_orders.csv
- [ ] Every member created 10 test orders

Definition of done: An order can be fetched by order number and email from the store or the mock file.'
gh issue create --title 'Step 3: Parse rules from the four Shopify documents' --body 'Owner: P5 | Shadow: P4 | Due: Day 3-5

Goal: Extract the order-state matrix, return and cancellation rules and the 17 Liquid variables.

Deliverables:
- [ ] order_state_matrix.csv
- [ ] return_cancellation_rules.json (with source sentence and effective date)
- [ ] liquid_variables.json

Definition of done: Every rule is verified against its source sentence by the shadow.'
gh issue create --title 'Step 4: Customer-facing knowledge base documents' --body 'Owner: P1 | Shadow: P5 | Due: Day 3-5

Goal: Turn SOP sections 5, 6, 8 and Appendix A and B into 15-25 short shopper-facing policy files with real store values.

Deliverables:
- [ ] data/processed/policies/*.md with metadata
- [ ] No merchant admin steps in any file

Definition of done: Files reviewed by the shadow; placeholders are resolved to store values.'
gh issue create --title 'Step 5: Complete the FAQ file' --body 'Owner: P1 | Shadow: P5 | Due: Day 4-6

Goal: Replace generic answers with store values, grow to 100-150 rows, add Hindi and Hinglish.

Deliverables:
- [ ] data/processed/faq_final.csv with language and store_value_source columns

Definition of done: No answer promises a number that is not in the store values.'
gh issue create --title 'Step 6: Chunking, embeddings and vector database' --body 'Owner: P2 | Shadow: P1 | Due: Day 5-6

Goal: Chunk policies and FAQ, embed with the multilingual model, index in Chroma.

Deliverables:
- [ ] src/ingest.py working
- [ ] Vector store builds from a clean clone

Definition of done: build_index() runs end to end and metadata is searchable.'
gh issue create --title 'Step 7: Retrieval: baseline, hybrid, reranker' --body 'Owner: P2 | Shadow: P1 | Due: Day 6-8

Goal: Build dense retrieval, add BM25 hybrid and a reranker. Save metrics for each version.

Deliverables:
- [ ] src/retrieval.py with retrieve(query, k)
- [ ] Hit rate and MRR table for each configuration

Definition of done: Switching mode in config.yaml changes the retrieval method.'
gh issue create --title 'Step 8: Shopify API integration' --body 'Owner: P4 | Shadow: P3 | Due: Day 4-6

Goal: Token exchange, GraphQL orders query, order number and email verification.

Deliverables:
- [ ] src/shopify_client.py with get_order_status()
- [ ] Tests for correct and wrong email

Definition of done: Wrong email never reveals whether the order exists.'
gh issue create --title 'Step 9: Router, decision logic and generation' --body 'Owner: P3 | Shadow: P2 | Due: Day 7-9

Goal: Route intents, apply SOP decision rules for cancel and return, generate cited answers, add guardrails and escalation.

Deliverables:
- [ ] src/router.py and src/generation.py
- [ ] answer(query, session) contract
- [ ] Escalation with a handoff summary

Definition of done: The bot refuses and escalates correctly on the starter refusal examples.'
gh issue create --title 'Step 10: Multilingual support' --body 'Owner: P3 | Shadow: P2 | Due: Day 8-10

Goal: English, Hindi and Hinglish replies with the same decisions.

Deliverables:
- [ ] Language-wise accuracy table

Definition of done: Accuracy gap between languages is measured and documented.'
gh issue create --title 'Step 11: Test set (60-100 questions)' --body 'Owner: P5 | Shadow: P4 | Due: Day 5-8

Goal: Build the test set from customer queries, SOP rules and the team'"'"'s own questions.

Deliverables:
- [ ] data/eval/test_set.csv with expected answer, source, language, answerable

Definition of done: Includes unanswerable, adversarial, wrong-email and Hindi/Hinglish questions.'
gh issue create --title 'Step 12: Evaluation and ablation' --body 'Owner: P5 | Shadow: P4 | Due: Day 9-11

Goal: Run Ragas and system metrics, build the ablation table and write the error analysis.

Deliverables:
- [ ] data/eval/results/
- [ ] Ablation table
- [ ] Error analysis with root causes

Definition of done: Each member analysed 5 failures.'
gh issue create --title 'Step 13: App and deployment' --body 'Owner: P4 | Shadow: P3 | Due: Day 11-12

Goal: Streamlit chat app with sources and feedback, deployed online.

Deliverables:
- [ ] app.py
- [ ] Public demo link

Definition of done: App runs from a clean clone and secrets are not in the repo.'
gh issue create --title 'Step 14: Dashboard, report and presentation' --body 'Owner: P5 | Shadow: P4 | Due: Day 12-14

Goal: Return analytics dashboard from the sales dataset, final report, slides and README.

Deliverables:
- [ ] Dashboard
- [ ] Report
- [ ] Slides
- [ ] README with team contributions

Definition of done: Mock viva done; every member can explain every module.'
