# 11. Agentic Security Alert Triage & Threat-Intel Correlator

A runnable local agent workflow that validates security alerts, correlates indicators against a small local threat-intelligence feed, scores priority, retrieves an event-specific analyst playbook, and routes alerts for review.

## Architecture

`Alert intake → schema validator → IOC lookup tool → risk scorer → playbook retriever → analyst routing + audit-safe JSON`

The orchestration is deterministic and inspectable. It demonstrates agent-style tool selection and staged reasoning without requiring an LLM, SIEM account, or external network.

## Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/agent.py --alerts examples/alerts.json --feed examples/ioc_feed.json
pytest -q
```

## Safety and limitations

- Uses synthetic example alerts and a tiny illustrative local IOC feed; indicators are documentation/test values, not live threat intelligence.
- Never blocks an IP, isolates an endpoint, disables an account, or changes a security control.
- Risk scores are transparent heuristics, not calibrated probabilities.
- A production integration needs authenticated read-only SIEM feeds, threat-feed provenance, deduplication storage, analyst feedback, and security review.
