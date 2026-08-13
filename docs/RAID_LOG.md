# RAID Log — CryptoAI Real-Time Cryptocurrency Intelligence Agent

## Risks

| ID | Risk | Likelihood | Impact | Mitigation | Status |
|---|---|---|---|---|---|
| R1 | Public CoinGecko API rate limits could throttle live-price responses under load | Medium | Medium | Add caching / backoff at production scale (not implemented in this build) | Open |
| R2 | Lambda default 3-second timeout too short for external API call | High | High | Increased Lambda timeout to 3 minutes | Closed |
| R3 | Agent could hallucinate a price instead of invoking the action group | Low | High | Action group description explicitly instructs the model to always use the tool for current/live/today's price requests | Closed |
| R4 | Guardrail default thresholds may under- or over-block edge-case prompts | Medium | Medium | Default thresholds used for this lab; would require adversarial tuning before production use | Open |
| R5 | Knowledge base root-account restriction blocks setup if wrong IAM context used | Low | High | Used dedicated IAM user with administrator access per prerequisite | Closed |

## Assumptions

| ID | Assumption | Validation Status |
|---|---|---|
| A1 | Default chunking (~300 tokens) is adequate for the sample knowledge base size | Validated via successful sync and retrieval test |
| A2 | Nova Pro is sufficient for both instruction-following (routing) and RAG synthesis without fine-tuning | Validated via UAT |
| A3 | CoinGecko public endpoint requires no authentication for this lab's query volume | Validated |

## Issues

| ID | Issue | Resolution | Status |
|---|---|---|---|
| I1 | Lambda timed out on first CoinGecko call using default 3s timeout | Increased Lambda timeout to 3 minutes under Configuration → General configuration | Resolved |
| I2 | Agent changes did not appear in test window after editing instructions | Re-ran "Prepare" step, which is required after any instruction, action group, or model change | Resolved |

## Dependencies

| ID | Dependency | Owner | Status |
|---|---|---|---|
| D1 | IAM user with administrator access (Bedrock Knowledge Bases unsupported under root account) | AWS account admin | Met |
| D2 | CoinGecko public API availability | External (CoinGecko) | Met |
| D3 | Amazon Titan Text Embeddings V2 model access enabled in Bedrock | AWS Bedrock model access | Met |
| D4 | Amazon Nova Pro model access enabled in Bedrock | AWS Bedrock model access | Met |
