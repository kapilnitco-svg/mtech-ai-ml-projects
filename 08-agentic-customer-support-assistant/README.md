# 08 — Agentic Customer Support Triage & Resolution Assistant
A privacy-aware local workflow triages a customer message, retrieves a matching knowledge article, drafts a reply and routes sensitive or unsupported cases to a human team. It never sends messages or changes accounts.

## Architecture
```mermaid
flowchart TD
 A[Incoming message] --> B[Privacy filter]
 B --> C[Triage agent]
 C --> D[Knowledge retriever]
 D --> E[Response drafting agent]
 E --> F[Routing guardrail]
 F --> G[Draft, evidence and trace]
```

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --input examples/case.json
pytest -q
```

## Capabilities and limitations
Includes deterministic triage, local evidence IDs, email/phone redaction, security-first routing and draft-only output. The knowledge base is illustrative and incomplete; regex redaction and keyword classification can miss context or identifiers. Billing, outage, security and unknown requests require human review. This is a rule-based MVP, not a production LLM support agent. No CRM, payment, identity, email or status-page integration is active.
