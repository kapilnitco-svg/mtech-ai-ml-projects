# Agentic IT Incident Response Coordinator

A local-first, multi-step agent workflow that triages an incident, retrieves a matching runbook, reads mock service metrics, and produces a safe response plan for a human on-call engineer.

## Why this project

The default path is deterministic and local-first. An optional OpenAI Responses API planner can select from a strict allowlist of local read-only tools. Each specialist function has a narrow input/output contract, and the orchestrator applies deterministic policy checks and an approval gate. No production integration is connected.

## Workflow

1. **Triage agent** classifies incident severity from the incident text.
2. **Runbook tool** retrieves the closest local knowledge entry.
3. **Metrics tool** reads a supplied mock metrics snapshot.
4. **Planner** ranks investigation steps and proposes a next action.
5. **Safety gate** marks high-impact responses for human approval. No production action is executed.

```mermaid
flowchart TD
 A[Incident payload] --> B[Schema and policy validation]
 B --> C[Deterministic triage]
 C --> D{Planner mode}
 D -->|Default| E[Local deterministic planner]
 D -->|Optional| F[LLM selects allowlisted read-only tools]
 F --> G[Runbook and mock metrics tools]
 E --> H[Policy and approval gate]
 G --> H
 H --> I[Human-readable response plan]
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

### Optional LLM-directed tool planning

The default remains deterministic and free of API calls. To try the optional LLM planner, install its separate dependency and configure your own API key:

```bash
pip install -r requirements-llm.txt
# macOS/Linux
export OPENAI_API_KEY="your-key"
# Windows PowerShell
$env:OPENAI_API_KEY="your-key"

python src/agent.py --mode llm --input examples/incident.json
```

The optional planner uses the OpenAI Responses API. It may select only two local, read-only tools: `search_runbook` and `read_service_metrics`. Tool names and arguments are validated before execution. Policy-based severity remains authoritative, and the result is always recommendation-only. No shell, ticketing, monitoring, or production remediation tool is exposed.

Set `OPENAI_MODEL` to choose a different model, or pass `--model`. API usage may incur charges; no key is needed for the default mode or the mocked unit tests. Never commit the key.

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
