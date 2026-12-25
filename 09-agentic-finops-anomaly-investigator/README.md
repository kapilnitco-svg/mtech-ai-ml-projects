# 09 — Agentic FinOps Spend Anomaly Investigator

A local-first agent workflow that validates a monthly spend snapshot, detects unusual service-level increases, retrieves a service-specific investigation playbook, and routes findings for human review.

## Architecture

`Input Validator → Spend Analyzer → Anomaly Detector → Playbook Retriever → Approval Guardrail → JSON Report`

## Run

```bash
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
python src/agent.py --input examples/spend.json
pytest -q
```

## What it demonstrates
- Structured intake validation and spend aggregation.
- Relative baseline comparison with configurable threshold in the detection function.
- Tool-like local playbook retrieval by cloud service.
- Traceable recommendations and a human-approval gate.

## Safety and limitations
This demo uses synthetic local spend data, not a cloud billing API. It does not create, stop, resize, or delete resources and does not execute cost-saving changes. A percentage increase is a review signal, not proof of waste or fraud. Production use needs currency/period normalization, seasonality-aware baselines, billing-data permissions, and finance-owner approval.
