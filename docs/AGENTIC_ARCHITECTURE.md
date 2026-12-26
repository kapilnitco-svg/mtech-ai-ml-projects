# Agentic Projects: Architecture and Extension Plan

Projects 05–10 use a consistent, inspectable workflow pattern. The current implementations are **deterministic local-first agentic workflow prototypes**: specialist stages, local/mock tools, explicit routing, traces, and human-approval boundaries. They are not represented as LLM-powered autonomous agents or production integrations.

## Shared execution pattern

```mermaid
flowchart TD
    A[Request or batch input] --> B[Schema and safety validation]
    B --> C[Specialist analysis]
    C --> D[Local tool or knowledge retrieval]
    D --> E[Evidence-backed plan]
    E --> F[Policy and risk guardrail]
    F --> G{Human approval needed?}
    G -->|Yes| H[Hold and produce review package]
    G -->|No| I[Produce recommendation]
    H --> J[Structured result and trace]
    I --> J
```

## Project-specific stages

| Project | Specialist stages | Tools/evidence | Safety boundary |
|---|---|---|---|
| 05 – IT Incident Coordinator | Intake, severity triage, runbook selection, response planning | Local runbook and mock observability metrics | No production action; high/critical incidents require on-call review |
| 06 – Procurement Invoice Auditor | Invoice validation, arithmetic reconciliation, vendor policy, duplicate check, routing | Local vendor policy and known-invoice list | Never approves or sends payment; exceptions go to human review |
| 07 – Change Risk Reviewer | Change intake, security/database/deployment risk, validation planning | Deterministic risk rules and declared test/file lists | High-risk or untested changes are held; no code is deployed |
| 08 – Customer Support Assistant | PII redaction, category triage, knowledge retrieval, reply drafting | Local knowledge base | Draft only; no message sent, no refund promised, sensitive cases escalated |
| 09 – FinOps Investigator | Spend validation, baseline comparison, anomaly detection, playbook retrieval | Local spend snapshot and service playbooks | Recommendation only; no cloud resource changes |
| 10 – Data Quality Orchestrator | Contract validation, profiling, issue detection, remediation planning | Local JSON batch and quality rules | Source rows are not mutated; remediation requires data-owner approval |

## Contracts for future live adapters

Any external adapter must implement a narrow, testable contract:

1. **Read-only by default:** fetch only the minimum required data. No write scopes for the first integration milestone.
2. **Typed input/output:** validate payloads at the adapter boundary; reject malformed, oversized, or unexpected fields.
3. **Timeouts and retries:** set explicit network timeouts, bounded retries, and backoff. Never retry non-idempotent actions automatically.
4. **Evidence provenance:** include source identifier, retrieval time, and relevant record fields in the result.
5. **Credential hygiene:** read secrets from environment/secret manager; never commit tokens or log authorization headers.
6. **Human approval:** any payment, production remediation, account change, customer communication, or data mutation remains gated.
7. **Mock parity:** every adapter must have a deterministic fake implementation so tests run without paid services or credentials.

## Evaluation plan

- Unit tests: schema boundaries, malformed values, threshold edges, duplicate records, and safety invariants.
- Contract tests: each real adapter and its fake must satisfy the same interface.
- Golden scenarios: report per-class precision, recall, F1, support, false positives, and false negatives. Synthetic cases are regression checks, not population accuracy.
- Resilience tests: timeouts, empty results, stale evidence, partial tool failures, and rate limits.
- Security checks: Bandit for first-party Python, pip-audit for dependency manifests, and manual review of findings.
- Human review: have an independent reviewer inspect scenario labels and risk outcomes before publishing performance claims.

## Roadmap to stronger agentic capability

1. Keep deterministic policy and safety checks as the final authority.
2. Add an optional LLM planner behind a provider interface, with structured outputs and explicit tool allowlists.
3. Let the planner propose tool calls; validate every proposed call against a schema and policy before execution.
4. Add read-only real adapters one at a time, beginning with a sandbox or mock endpoint.
5. Evaluate planner outputs against expanded, independently reviewed scenarios and adversarial inputs.
6. Only consider write-capable integrations after audit logging, idempotency, rollback, approval, and security review are in place.

An LLM must never be allowed to bypass the policy gate or directly execute high-impact actions.
