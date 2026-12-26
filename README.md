# M.Tech AI/ML Portfolio

<p align="center">
  <strong>Ten practical AI/ML and agentic AI projects — built, tested, and documented incrementally.</strong>
</p>

<p align="center">
  <a href="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/smoke-checks.yml"><img src="https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/workflows/smoke-checks.yml/badge.svg?branch=main" alt="Project checks"></a>
  <img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11-blue?logo=python" alt="Python 3.10 and 3.11">
  <img src="https://img.shields.io/badge/Focus-AI%20%7C%20ML%20%7C%20NLP%20%7C%20CV-informational" alt="AI ML NLP Computer Vision">
</p>

## About this repository

This repository brings together ten M.Tech AI/ML and agentic AI project implementations. Each project has its own source code, setup instructions, evaluation approach, and limitations. The aim is to make the work understandable, reproducible, and suitable for technical review—not just to display a headline accuracy number.

## Project portfolio

| # | Project | Main technologies | Current status |
|---|---|---|---|
| 01 | [Government Complaint Classification](01-government-complaint-classification/) | Python, scikit-learn, TF-IDF, Linear SVM, Streamlit | Core model evaluated |
| 02 | [PhysioVision AI](02-physiovision-ai/) | Python, MediaPipe Pose, OpenCV, joint-angle logic | Prototype and dataset inspection |
| 03 | [Evidence-Grounded Summarization](03-evidence-grounded-summarization/) | Python, Sentence Transformers, MiniLM, FAISS, BART, ROUGE | Paper-aligned implementation; benchmark validation pending |
| 04 | [SMS Spam Detection](04-sms-spam-detection/) | Python, scikit-learn, TF-IDF, Logistic Regression, AWS SAM | Model evaluated; deployment blueprint |\n| 05 | [Agentic IT Incident Response Coordinator](05-agentic-it-incident-coordinator/) | Python, agent orchestration, runbook retrieval, metrics tools, approval gates | CI verified |\n| 06 | [Agentic Procurement Invoice Auditor](06-agentic-procurement-invoice-auditor/) | Python, policy tools, invoice validation, exception routing, human review | CI verified |\n| 07 | [Agentic Change Risk Reviewer](07-agentic-change-risk-reviewer/) | Python, specialist agents, risk rules, validation planning, human review | Local MVP; CI validation pending |\n| 08 | [Agentic Customer Support Triage Assistant](08-agentic-customer-support-assistant/) | Python, triage, local retrieval, privacy filter, safe response drafting | CI verified |
| 09 | [Agentic FinOps Spend Anomaly Investigator](09-agentic-finops-anomaly-investigator/) | Python, spend analysis, anomaly detection, playbook retrieval, approval guardrail | CI validation pending |
| 10 | [Agentic Data Quality Remediation Orchestrator](10-agentic-data-quality-remediation-orchestrator/) | Python, schema validation, profiling, quality rules, remediation planning | CI verified |\n| 11 | [Agentic Security Alert Triage & Threat-Intel Correlator](11-agentic-security-alert-triage/) | Python, IOC correlation, risk scoring, playbook retrieval, analyst routing | CI validation running |\n| 12 | [Agentic Release Readiness & Deployment Gatekeeper](12-agentic-release-readiness-gatekeeper/) | Python, release policy checks, risk evaluation, approval gate | CI validation running |

## Verified evaluation snapshot

The following are measured repository results on the stated held-out datasets. They are not promises of performance on other populations or datasets.

| Project | Evaluation data | Verified results |
|---|---|---|
| Complaint classification | NYC 311 benchmark; 179 test rows | Accuracy **93.85%**; macro F1 **95.39%** |
| SMS spam detection | UCI SMS; 1,032 test rows | Accuracy **97.58%**; spam precision **86.52%**; spam recall **95.31%**; spam F1 **90.71%**; macro F1 **94.66%** |
| PhysioVision AI | REHAB26-ViewAngles metadata inspected | Full participant-independent model evaluation pending |
| Evidence-grounded summarization | CNN/DailyMail sample | Updated FACS benchmark pending; paper-reported scores are not repository-reproduced scores |

### Important interpretation

- Complaint classification uses published NYC complaint type/descriptor fields and agency labels. It is a US benchmark, not an evaluation on Indian free-form government complaints.
- The SMS model's accuracy and macro F1 exceed 94%, but spam precision and spam F1 are lower. Review the confusion matrix and error costs before use.
- PhysioVision should be evaluated with repetition-count error, agreement, and landmark visibility—not a generic accuracy claim. It is an educational prototype, not a medical device.
- The FACS paper reports **94% hallucination-detection accuracy** on a separate 50-sample evaluation and **95% overall accuracy** on 200 samples. These are paper-reported values; they are not yet independently reproduced here. ROUGE is not accuracy, and lexical overlap confidence is not proof of factual correctness.

## Project documentation

- [Architecture diagrams](docs/architecture.md)
- [Dataset and pretrained-model citations](CITATION.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Security and responsible-use policy](SECURITY.md)
- [Development roadmap](docs/ROADMAP.md)

## Repository structure

```text
mtech-ai-ml-projects/
├── 01-government-complaint-classification/
├── 02-physiovision-ai/
├── 03-evidence-grounded-summarization/
├── 04-sms-spam-detection/\n├── 05-agentic-it-incident-coordinator/\n├── 06-agentic-procurement-invoice-auditor/\n├── 07-agentic-change-risk-reviewer/\n├── 08-agentic-customer-support-assistant/
├── 09-agentic-finops-anomaly-investigator/
├── 10-agentic-data-quality-remediation-orchestrator/
├── .github/workflows/
│   └── smoke-checks.yml
└── docs/
    └── ROADMAP.md
```

## Getting started

1. Open the project folder you want to explore.
2. Read its README for prerequisites, dataset notes, and commands.
3. Create a virtual environment and install that project's `requirements.txt`.
4. Run the documented example or tests.
5. Check the evaluation section before interpreting results.

Each project has separate dependencies; avoid installing all requirements into one shared environment.

## Quality and reproducibility

- GitHub Actions runs syntax checks, unit tests, and selected dataset/model evaluation jobs.
- Test splits are kept separate from training and validation where documented.
- Demo/synthetic data is used only for pipeline checks, never as evidence of real-world performance.
- Dataset and pretrained-model licences must be respected.
- Do not commit credentials, API keys, personal data, or confidential records.

## Roadmap

See [the project roadmap](docs/ROADMAP.md) for the next implementation and validation milestones.

## Maintainer

**Kapil Nandagiri**  
M.Tech Computer Science | AI/ML Projects

- GitHub: [@kapilnitco-svg](https://github.com/kapilnitco-svg)
- Repository: [mtech-ai-ml-projects](https://github.com/kapilnitco-svg/mtech-ai-ml-projects)

---

*Academic portfolio project. Results are dataset-specific; review each project's limitations before reuse.*
