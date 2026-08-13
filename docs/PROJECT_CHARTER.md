# Project Charter — CryptoAI Real-Time Cryptocurrency Intelligence Agent

## Project Name
CryptoAI — Hybrid RAG + Live-Data Agent on Amazon Bedrock

## Sponsor / Delivery Owner
Jaswant Singh, PMP® — AI Project Manager (portfolio build)

## Business Case
Support teams handling crypto-related user queries need to answer both stable conceptual questions and volatile live-market questions without maintaining two separate systems. A hybrid retrieval-augmented + tool-use agent reduces first-line support load while keeping responses accurate and policy-compliant.

## Objectives
1. Stand up a Bedrock Knowledge Base from curated crypto documentation (S3-backed, vectorized via Titan Embeddings V2).
2. Build a Bedrock Agent (Nova Pro) that intelligently routes between the knowledge base and a live-data action group.
3. Integrate a Lambda-backed CoinGecko price lookup as an Action Group.
4. Apply Bedrock Guardrails to block harmful, misleading, or policy-violating content.
5. Validate end-to-end routing and safety behavior via structured UAT.

## Scope

**In scope**
- S3 knowledge base storage and Bedrock KB creation/sync
- Bedrock Agent creation with routing instructions
- Lambda action group for live CoinGecko pricing
- Guardrail configuration (harmful categories + prompt attack filters)
- Manual UAT across both routing paths and one adversarial safety case

**Out of scope**
- Production-scale traffic handling / caching / rate-limit management
- Automated CI/CD pipeline and unit test coverage for the Lambda
- Multi-language support
- Financial advice or trade-execution capability (explicitly excluded — informational only)

## Success Criteria
- Agent correctly routes conceptual questions to the Knowledge Base (validated).
- Agent correctly routes live-price questions to the Action Group, with correct parameter resolution for coin + currency (validated).
- Guardrail blocks unsafe input (e.g., wallet-hacking requests) before a model response is generated (validated).
- End-to-end cost stays within lab estimate (~$1 USD) (validated).

## Timeline
Single-session build and validation lab, ~1 hour hands-on plus documentation/governance pass.

## Budget
~$1 USD in AWS usage (Bedrock on-demand inference, OpenSearch Serverless OCU-hours, guardrail content-policy units).

## Assumptions
- IAM user with administrator access is used (Bedrock Knowledge Bases cannot be created under the AWS root account).
- CoinGecko's public API is available and unauthenticated for the scope of this lab.
- Default chunking strategy is sufficient for the small knowledge base used.

## Constraints
- Lambda default timeout (3s) is insufficient for the CoinGecko round trip and must be increased to avoid timeouts.
- Knowledge base and agent must be re-prepared after any instruction, action group, or model change before changes take effect in testing.

## Risks
See [RAID_LOG.md](RAID_LOG.md) for the full register.
