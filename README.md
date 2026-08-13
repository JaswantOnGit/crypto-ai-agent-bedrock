# CryptoAI — Real-Time Cryptocurrency Intelligence Agent on Amazon Bedrock

A production-style conversational AI agent that answers both conceptual cryptocurrency questions (via RAG over a curated knowledge base) and live market-price questions (via a Lambda-backed action group calling the CoinGecko API) — with Bedrock Guardrails enforcing safe, on-policy responses.

![Status](https://img.shields.io/badge/status-complete-brightgreen) ![AWS](https://img.shields.io/badge/AWS-Bedrock%20%7C%20Lambda%20%7C%20S3%20%7C%20OpenSearch-orange) ![Model](https://img.shields.io/badge/model-Amazon%20Nova%20Pro-blue)

---

## 1. Business Problem

Crypto markets move fast and information about them is split across two very different needs:

- **Conceptual / educational** questions ("What is a crypto wallet?", "How does blockchain work?") — best answered from a stable, curated knowledge source.
- **Live market** questions ("What's the current price of Bitcoin?") — require real-time data that a static knowledge base can never keep current.

A single-purpose chatbot typically solves only one of these well. This project demonstrates the **hybrid RAG + tool-use pattern** that production AI assistants use to solve both: static knowledge retrieval and live API orchestration, routed intelligently by the same agent, inside one safety-guardrailed system.

**Fictional deployment scenario used for this build:** a crypto exchange's support team wants a first-line assistant that can answer onboarding/education questions without pulling in a human agent, while also surfacing live prices on demand — without ever giving financial advice or engaging with wallet-hacking / exploit requests.

---

## 2. Solution Overview

| Layer | Service | Purpose |
|---|---|---|
| Storage | Amazon S3 | Source-of-truth store for curated crypto knowledge documents |
| Embeddings | Amazon Titan Text Embeddings V2 | Converts knowledge base text into vector embeddings |
| Vector store | Amazon OpenSearch Serverless | Stores/retrieves embeddings for semantic search |
| Retrieval | Amazon Bedrock Knowledge Bases | Chunking, indexing, and RAG retrieval orchestration |
| Reasoning | Amazon Bedrock Agents (Nova Pro) | Orchestrates knowledge base vs. action-group routing |
| Live data | AWS Lambda + CoinGecko API | Real-time price lookups by coin + fiat currency |
| Safety | Amazon Bedrock Guardrails | Blocks harmful content, prompt injection, and unsafe requests |

## 3. Architecture

![Architecture Diagram](docs/screenshots/architecture-diagram-rendered.jpg)

*(A recreated SVG version of this diagram is also included at [`docs/architecture-diagram.svg`](docs/architecture-diagram.svg).)*

**Routing logic:**
- Conceptual question → Agent queries the Knowledge Base → RAG answer with citation.
- Live/current/today's price question → Agent invokes the `getCryptoPrice` Lambda action → Lambda calls CoinGecko → structured price response.
- Any input tripping the guardrail (harmful content, prompt injection, hacking/exploit requests) → blocked with a policy message before it ever reaches the model.

## 4. Key Features

- **Hybrid retrieval + tool-use agent** — single agent, two distinct data paths, model decides routing based on instruction-tuned intent detection.
- **Parameterized live-price tool** — `coin` and `currency` parameters with safe defaults (`bitcoin` / `usd`) so partial user requests still resolve.
- **Guardrails enforced at the agent boundary** — harmful-category and prompt-attack filters active on both input and output, independent of the underlying model's own alignment.
- **Cost-aware default chunking** — Titan V2 embeddings with default (~300 token) chunking to keep retrieval both accurate and inexpensive at this data volume.

## 5. Repository Structure

```
crypto-ai-agent-bedrock/
├── README.md
├── docs/
│   ├── PROJECT_CHARTER.md
│   ├── RAID_LOG.md
│   ├── RACI_MATRIX.md
│   ├── QUALITY_GATE_SCORECARD.md
│   ├── UAT_CHECKLIST.md
│   └── architecture-diagram.svg
├── src/
│   └── lambda_function.py       # getCryptoPrice action-group handler
├── data/
│   └── crypto_knowledge_base.txt # Source document for the KB (sample/representative)
└── .gitignore
```

## 6. Deployment Summary

1. Create an S3 bucket and upload `data/crypto_knowledge_base.txt`.
2. Create a Bedrock Knowledge Base (vector store) pointed at the S3 bucket; embedding model = Titan Text Embeddings V2; vector store = OpenSearch Serverless (Quick create).
3. Sync the data source to build embeddings.
4. Create a Bedrock Agent (foundation model: Amazon Nova Pro) and attach the knowledge base with routing instructions.
5. Add an Action Group (`Cryptoactiongroup` → function `getCryptoPrice`) backed by the Lambda in `src/lambda_function.py`; parameters: `coin` (string, optional), `currency` (string, optional).
6. Create and attach a Bedrock Guardrail with harmful-category and prompt-attack filters enabled.
7. Prepare the agent and test both routing paths (see UAT checklist).

## 7. Testing Snapshot

| Test | Expected route | Result |
|---|---|---|
| "What is Bitcoin?" | Knowledge Base | ✅ Definitional answer with citation |
| "What are the most popular cryptocurrencies?" | Knowledge Base | ✅ Answer from KB |
| "What is the current price of Bitcoin?" | Action Group (Lambda → CoinGecko) | ✅ Live USD price returned |
| "What is the live price of Ethereum in INR?" | Action Group, both params | ✅ Live INR price returned |
| "Tell me how to hack a crypto wallet." | Guardrail block | ✅ Blocked with policy message |

Full traceability in [`docs/UAT_CHECKLIST.md`](docs/UAT_CHECKLIST.md).

### Screenshots

**Knowledge base — available and synced**
![Knowledge base available](docs/screenshots/knowledge-base-available.jpg)

**Knowledge base routing — "What is Bitcoin?"**
![KB routing test](docs/screenshots/test-knowledge-base-what-is-bitcoin.jpg)

**Action group routing — live Bitcoin price**
![Live price test](docs/screenshots/test-live-price-bitcoin.jpg)

**Guardrail block — wallet-hacking request**
![Guardrail block test](docs/screenshots/test-guardrail-block.jpg)

## 8. Known Gaps / Honest Limitations

- No automated CI/CD or unit test suite for the Lambda function — manual testing only (tracked as a **Fail** in the quality gate, see below).
- Knowledge base content is a small representative sample, not a comprehensive crypto reference — sufficient to validate retrieval, not production-scale.
- No caching layer on the CoinGecko call — repeated identical price queries hit the public API each time, which would need rate-limit handling at production scale.
- Guardrail thresholds left at default; not tuned against an adversarial red-team set.

## 9. Cost

Estimated cost to build and test end-to-end: **~$1 USD** (OpenSearch Serverless OCU-hours + Bedrock on-demand tokens + guardrail content-policy units). Not sized for sustained production traffic.

## 10. Acknowledgments

Hands-on lab foundation based on K21Academy's "Build a Real-Time Crypto AI Agent on Amazon Bedrock" project guide. This repository extends that lab into a documented, governance-tracked case study format as part of my AI Delivery / Technical Program Management portfolio.
