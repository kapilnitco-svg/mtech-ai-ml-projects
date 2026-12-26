# Portfolio Demo Guide

This guide gives a repeatable, interview-friendly way to demonstrate the ten projects without claiming unmeasured performance.

## Before the demo

Use Python 3.11 and create a separate virtual environment inside the project you are demonstrating. Install only that project's dependencies:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

Run each command from its project directory. For projects that use downloaded datasets or pretrained models, follow that project's README first; those downloads are not required for the local agentic examples.

## Ten-project walkthrough

| Project | What to demonstrate | Reproducible check |
|---|---|---|
| 01 – Government Complaint Classification | TF-IDF + Linear SVM pipeline, held-out metrics, confusion matrix, and low-confidence/human-review limitations. | `python -m pytest -q tests` |
| 02 – PhysioVision AI | Landmark visibility, joint-angle calculation, and repetition-counter state transitions. Explain camera and participant-independent validation gaps. | `python -m pytest -q tests` |
| 03 – Evidence-Grounded Summarization | Retrieval/evidence selection, summary generation, and evidence-overlap warning. Explain why ROUGE is not a factuality metric. | `python -m pytest -q tests` |
| 04 – SMS Spam Detection | Validation-selected threshold, held-out precision/recall, confusion matrix, and Lambda handler/deployment blueprint. | `python -m pytest -q tests` |
| 05 – IT Incident Coordinator | Deterministic baseline plus optional LLM-selected read-only tools; show the allowlist, model trace, and approval gate. | `python -m pytest -q tests && python src/agent.py --input examples/incident.json` (deterministic); optional `--mode llm` requires a separately configured API key. |
| 06 – Procurement Invoice Auditor | Invoice checks, line-total reconciliation, vendor policy, duplicate detection, and payment safety boundary. | `python -m pytest -q tests && python src/agent.py --input examples/invoice.json` |
| 07 – Change Risk Reviewer | Intake validation, risk rules, validation plan, and hold-for-human-review behavior. | `python -m pytest -q tests && python src/agent.py --input examples/change.json` |
| 08 – Customer Support Assistant | PII redaction, category routing, local knowledge retrieval, safe reply draft, and no-send boundary. | `python -m pytest -q tests && python src/agent.py --input examples/case.json` |
| 09 – FinOps Anomaly Investigator | Spend-vs-baseline comparison, service playbook retrieval, budget utilization, and recommendation-only behavior. | `python -m pytest -q tests && python src/agent.py --input examples/spend.json` |
| 10 – Data Quality Orchestrator | Schema profiling, null/duplicate/enum/amount checks, remediation proposals, and source-preservation guarantee. | `python -m pytest -q tests && python src/agent.py --input examples/batch.json` |

## Suggested 5-minute interview flow

1. **Start with the problem:** who experiences it, what input the system receives, and what output/action it produces.
2. **Show the architecture:** explain the pipeline stages and why each stage exists.
3. **Run one example:** use the documented local sample so the demo does not depend on external credentials.
4. **Show tests and evaluation:** distinguish unit tests, synthetic golden scenarios, and held-out dataset metrics.
5. **Explain a failure mode:** show what happens with invalid, ambiguous, sensitive, or high-risk input.
6. **State the boundary:** identify what is mocked, what is deterministic, what needs human approval, and what has not been validated in production.

## Accuracy and claims policy

- Report dataset, split, sample count, metric definition, and limitations with every model score.
- The six agentic projects currently demonstrate deterministic orchestration patterns, local/mock tools, traces, and safety gates. Do not describe them as LLM-powered or production-integrated unless those capabilities are actually implemented and separately evaluated.
- Golden-scenario scores measure agreement with the repository's small, hand-labelled regression cases. They are not estimates of real-world accuracy.
- Do not claim deployment, live cloud integration, medical validity, or production readiness based only on a local CLI run.
