# Team Execution Plan (5 members)

Idea: every module has one **owner** and one **shadow**, and some tasks are done by **all five**, so nobody misses any part of the project.

## Roles

| # | Role | Owner builds |
|---|---|---|
| P1 | Data and Knowledge Base | Policy files and FAQ, cleaning, chunking, metadata, Hindi and Hinglish content |
| P2 | Retrieval | Embeddings, Chroma, hybrid search, reranker, retrieval metrics |
| P3 | LLM and agent logic | Prompt, Groq, intent router, SOP decision logic, guardrails, escalation, multilingual replies |
| P4 | Shopify and app | Dev store, Dev Dashboard app, token client, order tool, Streamlit app, deployment |
| P5 | Evaluation and reporting | Rules parsing, test set, Ragas, ablation, error analysis, dashboard, report, presentation |

## Shadow system

| Owner | Shadow |
|---|---|
| P1 | P5 |
| P2 | P1 |
| P3 | P2 |
| P4 | P3 |
| P5 | P4 |

The shadow reviews every pull request on the owner's module, does one pair-working session (30 to 45 minutes), and must be able to run and explain that module. Nobody merges their own pull request.

## Tasks for all five

1. Day 1 kickoff: clone the repo, create your own Groq key, run the starter notebook.
2. Every member creates 10 test orders in the Shopify dev store and fetches one through the API.
3. Every member writes 10 test questions (some in Hindi or Hinglish, some unanswerable, some tricky).
4. Every member runs the full pipeline end to end once (query, retrieval, answer, evaluation).
5. A 10-minute teach-back at the end of each phase: the owner explains, the shadow and others ask questions.
6. Mock viva before the final: a random member gets a question on a random module.
7. Report: each member writes their own module section and one paragraph on how their shadow module works.

## Timeline (14 working days)

| Phase | Days | Owners | Everyone |
|---|---|---|---|
| 0. Setup | 1 | P1: repo and config. P4: dev store and app | Kickoff, setup, starter notebook, test questions |
| 1. Data | 2-3 | P1: documents and FAQ. P5: test set format | Read all documents, note 5 gaps each |
| 2. Baseline RAG | 3-5 | P2: retrieval. P3: prompt and generation. P4: Shopify tool | Teach-back 1: data, retrieval, generation |
| 3. Integration | 6-7 | P3: router. P4: app | Test the bot with 15 queries each, log bugs |
| 4. Evaluation | 8-10 | P5: Ragas. P2: hybrid and reranker. P1: multilingual tests | Teach-back 2: explain one metric each |
| 5. Improve | 10-12 | P3: guardrails. P4: deploy. P1 and P2: fixes | Error analysis: 5 failures each with root cause |
| 6. Wrap-up | 13-14 | P5: report and presentation | Each writes their section, mock viva, final run |

## Working rules

- One shared repo, one branch per module, pull requests reviewed by the shadow (see `CONTRIBUTING.md`).
- One `config.yaml` for all settings so ablation runs are fair.
- 10-minute daily standup: what I did, what I will do, where I am stuck.
- Task board: GitHub Issues (texts in `github_issues.md`). Each issue lists owner, shadow, deadline.
- Secrets only in `.env`, never in GitHub.
- README has a "Team contributions" table for the submission.

## Final checklist

- Every member can run the pipeline without help.
- Every member can answer: how the data was built, how retrieval works, how the answer is generated, how the order comes from Shopify, how the evaluation was done.
- No section of the report, presentation or notebook belongs to only one person.
