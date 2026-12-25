# 10 — Agentic Data Quality Remediation Orchestrator

A local agent pipeline that profiles a batch, detects schema and content-quality issues, proposes targeted remediation, and recommends quarantine when critical defects are found.

## Architecture

`Schema Agent → Profiling Tool → Quality Rules Agent → Remediation Planner → Safety Gate → JSON Report`

## Run

```bash
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
python src/agent.py --input examples/batch.json
pytest -q
```

## What it demonstrates
- Batch contract validation and column-level null profiling.
- Duplicate-row, enum-drift, missing-column, and negative-value checks.
- Rule-to-remediation playbook mapping with explicit approval requirements.
- Read-only behavior and a trace of each orchestration stage.

## Safety and limitations
The sample is synthetic JSON, not a production warehouse connector. The agent never edits or deletes source records; every proposal requires data-owner approval. Duplicate detection currently compares whole rows, not business keys. Production use needs table-specific keys, schema versioning, lineage, data masking, alerting, and controlled remediation transactions.
