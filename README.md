# M.Tech AI/ML Portfolio

<p align="center">
  <strong>Exactly ten practical AI/ML and agentic AI projects — built, tested, and documented incrementally.</strong>
</p>

<p align="center">
  <a href="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/smoke-checks.yml"><img src="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/smoke-checks.yml/badge.svg?branch=main" alt="Project checks"></a>
  <a href="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/security-audit.yml"><img src="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/security-audit.yml/badge.svg?branch=main" alt="Security audit"></a>
  <img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11-blue?logo=python" alt="Python 3.10 and 3.11">
  <img src="https://img.shields.io/badge/Focus-AI%20%7C%20ML%20%7C%20NLP%20%7C%20CV-informational" alt="AI ML NLP Computer Vision">
</p>

## About this repository

This repository contains exactly ten portfolio projects. Each project has its own source code, setup instructions, evaluation approach, and limitations. The goal is reproducible engineering evidence—not an unsupported headline accuracy claim.

## Project portfolio

| # | Project | Main technologies | Current status |
|---|---|---|---|
| 01 | [Government Complaint Classification](01-government-complaint-classification/) | Python, scikit-learn, TF-IDF, Linear SVM, Streamlit | Held-out benchmark evaluated |
| 02 | [PhysioVision AI](02-physiovision-ai/) | Python, MediaPipe Pose, OpenCV, joint-angle logic | Prototype; participant-independent evaluation pending |
| 03 | [Evidence-Grounded Summarization](03-evidence-grounded-summarization/) | Python, Sentence Transformers, MiniLM, FAISS, BART, ROUGE | Paper-aligned implementation; benchmark validation pending |
| 04 | [SMS Spam Detection](04-sms-spam-detection/) | Python, scikit-learn, TF-IDF, Logistic Regression, AWS SAM | Held-out benchmark evaluated; deployment blueprint |
| 05 | [Agentic IT Incident Response Coordinator](05-agentic-it-incident-coordinator/) | Python, optional OpenAI Responses planner, allowlisted local tools, policy gates | Deterministic default + optional LLM tool planning; mocked safety tests |
| 06 | [Agentic Procurement Invoice Auditor](06-agentic-procurement-invoice-auditor/) | Python, invoice validation, policy tools, exception routing | Unit/CLI checks; golden-scenario evaluation added |
| 07 | [Agentic Change Risk Reviewer](07-agentic-change-risk-reviewer/) | Python, risk rules, validation planning, human review | Unit/CLI checks; golden-scenario evaluation added |
| 08 | [Agentic Customer Support Triage Assistant](08-agentic-customer-support-assistant/) | Python, triage, local retrieval, privacy filter, safe drafting | Unit/CLI checks; golden-scenario evaluation added |
| 09 | [Agentic FinOps Spend Anomaly Investigator](09-agentic-finops-anomaly-investigator/) | Python, spend analysis, anomaly detection, playbook retrieval | Unit/CLI checks; golden-scenario evaluation added |
| 10 | [Agentic Data Quality Remediation Orchestrator](10-agentic-data-quality-remediation-orchestrator/) | Python, schema validation, profiling, remediation planning | Unit/CLI checks; golden-scenario evaluation added |

## Verified model evaluation snapshot

These are measured results on the stated held-out datasets, not guarantees for other populations.

| Project | Evaluation data | Verified results |
|---|---|---|
| Complaint classification | NYC 311 benchmark; 179 test rows | Accuracy **93.85%**; macro F1 **95.39%** |
| SMS spam detection | UCI SMS; 1,032 test rows | Accuracy **97.58%**; spam precision **86.52%**; spam recall **95.31%**; spam F1 **90.71%**; macro F1 **94.66%** |
| PhysioVision AI | REHAB26-ViewAngles metadata inspected | Participant-independent model evaluation pending |
| Evidence-grounded summarization | CNN/DailyMail sample | ROUGE benchmark pending; paper-reported values are not repository-reproduced |

## Agentic workflow evaluation

Projects 05–10 now have a reproducible labelled golden-scenario evaluation script at [scripts/evaluate_agentic.py](scripts/evaluate_agentic.py). It measures:
- Exact-match accuracy and macro precision/recall/F1 for incident severity, invoice routing, change risk, and support category.
- Micro precision/recall/F1 and exact-match accuracy for FinOps anomaly detection and data-quality issue detection.

**Interpretation:** These cases are synthetic, hand-labelled regression scenarios designed to measure whether the current deterministic rules match explicit expected outcomes. Their scores are not estimates of real-world accuracy, and passing this suite does not establish production readiness. The workflow publishes the JSON metrics as a GitHub Actions artifact. Review the sample count and per-class results before interpreting any percentage.

Golden-scenario evaluation snapshot (synthetic regression cases; not real-world accuracy):

| Agentic project | Labelled scenarios | Measured result |
|---|---:|---:|
| IT incident severity | 12 | 100% exact-match accuracy; macro F1 1.00 |
| Procurement invoice routing | 10 | 100% exact-match accuracy; macro F1 1.00 |
| Change risk classification | 10 | 100% exact-match accuracy; macro F1 1.00 |
| Customer support category | 12 | 100% exact-match accuracy; macro F1 1.00 |
| FinOps anomaly detection | 10 service records | 100% exact-match accuracy; micro F1 1.00 |
| Data-quality issue detection | 8 batches | 100% exact-match accuracy; micro F1 1.00 |

[Browse workflow runs and download the latest evaluation artifact](https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions).

### Important limitations

- Complaint classification uses NYC complaint type/descriptor fields and responding agency labels. It is a US benchmark, not Indian free-form complaint data.
- SMS accuracy and macro F1 are high, but spam precision is lower; inspect false positives before deployment.
- PhysioVision should be evaluated with repetition-count MAE, agreement, and landmark visibility—not generic classification accuracy. It is an educational prototype, not a medical device.
- ROUGE measures lexical overlap with reference summaries; lexical evidence overlap is not proof of factual correctness.
- Project 05 has an optional OpenAI Responses-based planner that selects only allowlisted local read-only tools; the default remains deterministic. Projects 06–10 remain deterministic local-first workflows. Synthetic regression scores do not measure LLM reasoning or live integration reliability.

## Project documentation

- [Architecture diagrams](docs/architecture.md)
- [Agentic architecture and safe integration roadmap](docs/AGENTIC_ARCHITECTURE.md)
- [Dataset and pretrained-model citations](CITATION.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Security and responsible-use policy](SECURITY.md)
- [Automated security audit notes](docs/SECURITY_AUDIT.md)
- [Development roadmap](docs/ROADMAP.md)
- [Recruiter demo guide](docs/PORTFOLIO_DEMO_GUIDE.md)

## Repository structure

```text
mtech-ai-ml-projects/
├── 01-government-complaint-classification/
├── 02-physiovision-ai/
├── 03-evidence-grounded-summarization/
├── 04-sms-spam-detection/
├── 05-agentic-it-incident-coordinator/
├── 06-agentic-procurement-invoice-auditor/
├── 07-agentic-change-risk-reviewer/
├── 08-agentic-customer-support-assistant/
├── 09-agentic-finops-anomaly-investigator/
├── 10-agentic-data-quality-remediation-orchestrator/
├── scripts/
│   ├── evaluate_agentic.py
│   └── check_portfolio_structure.py
├── .github/workflows/
│   ├── smoke-checks.yml
│   └── security-audit.yml
└── docs/
    ├── AGENTIC_ARCHITECTURE.md
    ├── PORTFOLIO_DEMO_GUIDE.md
    ├── SECURITY_AUDIT.md
    └── ROADMAP.md
```

## Getting started

1. Open the project folder you want to explore.
2. Read its README for prerequisites, dataset notes, and commands.
3. Create a virtual environment and install that project's `requirements.txt`.
4. Run the documented example or tests.
5. Check the evaluation method and limitations before interpreting results.

Each project has separate dependencies; avoid installing all requirements into one shared environment.

## Quality and reproducibility

- GitHub Actions runs syntax checks, unit tests, CLI smoke checks, selected model evaluations, and a portfolio-integrity guard that rejects project folders outside 01–10.
- Test splits are kept separate from training and validation where documented.
- Demo/synthetic data is used only for pipeline and golden-scenario checks, never as evidence of population-level performance.
- Dataset and pretrained-model licences must be respected.
- Do not commit credentials, API keys, personal data, or confidential records.

## Maintainer

**Kapil Nandagiri**  
M.Tech Computer Science | AI/ML Projects

- GitHub: [@kapilnitco-svg](https://github.com/kapilnitco-svg)
- Repository: [mtech-ai-ml-projects](https://github.com/kapilnitco-svg/mtech-ai-ml-projects)

---

*Academic portfolio project. Results are dataset-specific; review each project's limitations before reuse.*
