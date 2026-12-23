# Agentic IT Incident Response Coordinator

A local-first, multi-step agent workflow that triages an incident, retrieves a matching runbook, reads mock service metrics, and produces a safe response plan for a human on-call engineer.

## Why this project

It demonstrates agentic workflow orchestration without pretending that a language model or production integration is connected. Each specialist function is a tool with a narrow input/output contract. The orchestrator combines the outputs and applies an approval gate.

## Workflow

1. **Triage agent** classifies incident severity from the incident text.
2. **Runbook tool** retrieves the closest local knowledge entry.
3. **Metrics tool** reads a supplied mock metrics snapshot.
4. **Planner** ranks investigation steps and proposes a next action.
5. **Safety gate** marks high-impact responses for human approval. No production action is executed.

```mermaid
flowchart TD
 A[Incident payload] --> B[Triage agent]
 B --> C[Runbook retrieval tool]
 B --> D[Mock metrics tool]
 C --> E[Response planner]
 D --> E
 E --> F[Policy and approval gate]
 F --> G[Human-readable response plan]
```

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --input examples/incident.json
```

## Tests

```bash
python -m pytest -q
```

## Example output fields

- Severity and matching runbook
- Likely cause and recommended checks
- Mock availability, error rate and p95 latency
- Proposed next action and approval requirement
- Explicit note that remediation is recommendation-only

## Safety and limitations

- The included metrics and runbooks are illustrative local data.
- No ticketing, monitoring, shell, or cloud API is called.
- The agent does not restart services, modify infrastructure, or touch customer data.
- Severity rules are transparent heuristics, not a trained classifier.
- Production use would require authenticated read-only integrations, audited approvals, incident-specific runbooks, and security review.
