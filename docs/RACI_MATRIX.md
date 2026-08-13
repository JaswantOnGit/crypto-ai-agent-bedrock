# RACI Matrix — CryptoAI Real-Time Cryptocurrency Intelligence Agent

R = Responsible · A = Accountable · C = Consulted · I = Informed

| Activity | AI Project Manager (Jaswant) | Cloud/Platform (AWS Bedrock) | External API Provider (CoinGecko) | End User |
|---|---|---|---|---|
| Define business problem & scope | A/R | I | – | I |
| Provision S3 bucket & upload knowledge data | R | I | – | – |
| Create & sync Bedrock Knowledge Base | R | A | – | – |
| Select embedding model (Titan V2) | R | A | – | – |
| Build Bedrock Agent + instructions | A/R | I | – | – |
| Configure Action Group + Lambda | R | I | I | – |
| Live price data provisioning | I | I | A/R | – |
| Configure Guardrails | A/R | I | – | I |
| Test agent (KB routing, action routing, safety) | A/R | I | I | C |
| Document governance artifacts | A/R | – | – | – |
| Cleanup / resource teardown | A/R | I | – | – |
