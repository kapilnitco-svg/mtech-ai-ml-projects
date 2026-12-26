# Project Roadmap

This roadmap tracks implementation and validation work. A milestone is marked complete only after the code and its evidence have been checked.

## 1. Government Complaint Classification

- [x] Build TF-IDF + Linear SVM baseline.
- [x] Evaluate on a held-out NYC 311 benchmark split.
- [x] Publish accuracy, macro precision, recall, F1, and confusion matrix artifact.
- [ ] Compare candidate models using training/validation data only.
- [ ] Evaluate on a representative, de-identified Indian complaint dataset before making India-specific claims.
- [ ] Add confidence/low-confidence handling and human-review guidance.

## 2. PhysioVision AI

- [x] Implement MediaPipe pose landmark and joint-angle prototype.
- [x] Implement repetition state-machine logic for supported exercises.
- [x] Inspect REHAB26-ViewAngles metadata.
- [ ] Validate sequence-to-annotation alignment.
- [ ] Create participant-independent train/validation/test evaluation.
- [ ] Report repetition-count MAE/error, agreement, landmark visibility, and exercise classification metrics.
- [ ] Document camera, lighting, occlusion, and dataset-size limitations.

## 3. Evidence-Grounded Summarization

- [x] Align chunking, MiniLM embedding, FAISS retrieval, and BART generation with the supplied FACS paper.
- [x] Add lexical evidence-overlap confidence and threshold warning.
- [x] Add automated evidence tests.
- [ ] Complete the CNN/DailyMail benchmark run and archive metrics.
- [ ] Reproduce hallucination detection only with a documented, labelled evaluation set and protocol.
- [ ] Compare lexical confidence with claim-level human annotation or a validated factuality measure.
- [ ] Document that the simulated reward is not a trained reinforcement-learning model.

## 4. SMS Spam Detection

- [x] Prepare UCI SMS data and remove exact duplicates.
- [x] Train TF-IDF + Logistic Regression baseline.
- [x] Select threshold on validation data and report untouched test metrics.
- [x] Add AWS SAM Lambda/API Gateway deployment blueprint and tests.
- [ ] Add deployment instructions with least-privilege IAM policy examples.
- [ ] Validate a deployed endpoint only after explicit AWS setup and approval.
- [ ] Add monitoring guidance for drift and false-positive review.

## 5. Agentic IT Incident Response Coordinator\n\n- [x] Implement incident severity triage and local runbook retrieval.\n- [x] Add mock metrics tool and response planning orchestration.\n- [x] Add human-approval gate and recommendation-only safety behavior.\n- [x] Add example input, setup documentation, and unit tests.\n- [x] Verify GitHub Actions test and CLI run.\n- [ ] Add authenticated read-only observability/ticketing adapters only after access and security review.\n\n## 6. Agentic Procurement Invoice Auditor\n\n- [x] Implement invoice schema checks and line-item recalculation.\n- [x] Add local vendor-policy lookup and duplicate invoice check.\n- [x] Add exception routing and payment safety boundary.\n- [x] Add example input, setup documentation, and unit tests.\n- [x] Verify GitHub Actions test and CLI run.\n- [ ] Add secure document ingestion and ERP read-only integration after policy review.\n\n## Repository-wide quality

- [x] Separate project folders and setup instructions.
- [x] Add GitHub Actions smoke checks and selected evaluation jobs.
- [x] Document measured results separately from paper-reported results.
- [ ] Add a consistent citation file for datasets and pretrained models.
- [ ] Add reproducible environment/version locking for each project.
- [ ] Add concise architecture diagrams and demo screenshots where appropriate.
- [ ] Review accessibility, privacy, licence, and security notes before public demos.

## Reporting rule

Never invent metrics or tune against the final test set. Report dataset, split strategy, sample count, metric definition, and limitations alongside every result.

## 7. Agentic Change Risk Reviewer

- [x] Implement change-request intake and schema validation.
- [x] Add security, database and deployment risk assessment rules.
- [x] Generate a validation plan and hold high-risk or untested changes for human review.
- [x] Add example, setup documentation and unit tests.
- [x] Verify GitHub Actions tests and CLI run.
- [ ] Add full diff parsing only with a safe, read-only repository adapter.

## 8. Agentic Customer Support Triage & Resolution Assistant

- [x] Implement deterministic case classification and local knowledge retrieval.
- [x] Add email/phone redaction and security-first routing.
- [x] Draft evidence-linked responses and escalate sensitive/unknown cases.
- [x] Add example, setup documentation and unit tests.
- [ ] Verify GitHub Actions tests and CLI run.
- [ ] Add CRM integration only with approved access, retention rules and human review.


## 9. Agentic FinOps Spend Anomaly Investigator

- [x] Validate spend snapshot and aggregate current period costs.
- [x] Detect service-level increases against local baselines.
- [x] Retrieve service-specific investigation playbooks.
- [x] Require human review; do not execute resource changes.
- [x] Add example, setup documentation and unit tests.
- [ ] Verify GitHub Actions tests and CLI run.
- [ ] Add billing adapters only after read-only permission and cost review.

## 10. Agentic Data Quality Remediation Orchestrator

- [x] Validate batch contract and profile required columns.
- [x] Detect nulls, duplicate rows, missing columns, enum drift and negative amounts.
- [x] Generate issue-specific remediation proposals with human approval.
- [x] Preserve source data; no automatic mutation.
- [x] Add example, setup documentation and unit tests.
- [ ] Verify GitHub Actions tests and CLI run.
- [ ] Add warehouse/lineage integration only after access and data-governance review.


## 11. Agentic Security Alert Triage & Threat-Intel Correlator

- [x] Validate alert schema and reject malformed events.
- [x] Correlate indicators against a local sample IOC feed.
- [x] Score alert priority and retrieve event-specific analyst playbooks.
- [x] Deduplicate alert IDs and route high-risk cases for analyst review.
- [x] Enforce recommendation-only behavior; no containment actions.
- [x] Add examples, setup documentation, and unit tests.
- [ ] Verify GitHub Actions tests and CLI run.

## 12. Agentic Release Readiness & Deployment Gatekeeper

- [x] Validate release manifest and required check evidence.
- [x] Evaluate test, security, migration, rollback, and owner-approval gates.
- [x] Retrieve environment-specific release policy checklist.
- [x] Route blockers and warnings to release-manager review.
- [x] Enforce no-deployment behavior; human approval remains mandatory.
- [x] Add example, setup documentation, and unit tests.
- [ ] Verify GitHub Actions tests and CLI run.
