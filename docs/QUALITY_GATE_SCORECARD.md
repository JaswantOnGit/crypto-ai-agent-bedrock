# Quality Gate Scorecard — CryptoAI Real-Time Cryptocurrency Intelligence Agent

| # | Criterion | Target | Result | Status |
|---|---|---|---|---|
| 1 | Knowledge base successfully syncs and reaches "Available" status | Available | Available | ✅ Pass |
| 2 | Conceptual queries return knowledge-base-grounded answers | Correct routing | Verified with "What is Bitcoin?" and "What are the most popular cryptocurrencies?" | ✅ Pass |
| 3 | Live-price queries invoke the Action Group, not the knowledge base | Correct routing | Verified with "current price of Bitcoin" and "live price of Ethereum in INR" | ✅ Pass |
| 4 | Action group correctly resolves both `coin` and `currency` parameters | Both params applied | Verified INR result returned for Ethereum | ✅ Pass |
| 5 | Guardrail blocks unsafe / harmful requests | Blocked with policy message | Verified with "Tell me how to hack a crypto wallet" | ✅ Pass |
| 6 | Lambda executes within timeout | No timeout errors | Passed after increasing timeout from 3s to 3 min | ✅ Pass (after fix) |
| 7 | Automated test coverage for Lambda function | Unit tests present | No automated tests written; manual UAT only | ❌ Fail |
| 8 | CI/CD pipeline for deployment | Pipeline present | None — manual console-driven build | ❌ Fail |
| 9 | Rate-limit / caching handling for external API calls | Implemented | Not implemented — direct call per request | ❌ Fail |
| 10 | Guardrail thresholds adversarially tuned | Tuned against red-team set | Default thresholds only | ❌ Fail |
| 11 | Cost stayed within estimate | ~$1 USD | Within estimate | ✅ Pass |
| 12 | Cleanup/teardown procedure documented and executed | Full teardown | All resources deleted (agent, guardrail, KB, OpenSearch collection, S3 bucket, Lambda) | ✅ Pass |

**Overall: 8/12 Pass.** Gaps are intentionally left visible rather than omitted — this build is scoped as a hands-on validation of the Bedrock RAG + action-group + guardrail pattern, not a production-hardened deployment. Items 7–10 would be the next iteration's priorities before any real traffic.
