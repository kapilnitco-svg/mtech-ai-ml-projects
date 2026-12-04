# M.Tech AI/ML Projects

This repository contains four academic AI/ML projects being developed and validated one by one.

## Project 1 — Government Complaint Classification and Department Routing

**Implementation completed so far**
- Cleaned and prepared the NYC 311 complaint benchmark using complaint type and descriptor fields.
- Built a text classification pipeline using TF-IDF features and a Linear Support Vector Classifier.
- Added department/category prediction and evaluation outputs.
- Added automated repository checks.

**Verified held-out results**
- Test examples: 179
- Accuracy: **93.85%**
- Macro precision: **96.08%**
- Macro recall: **95.32%**
- Macro F1: **95.39%**

**Current status:** Core classifier and evaluation are implemented; automated checks passed. Accuracy is slightly below 94%. This is a US 311 structured-field benchmark, not an Indian government free-form complaint dataset.

Project folder: [01-government-complaint-classification](01-government-complaint-classification/)

## Project 2 — PhysioVision AI: Pose Estimation and Exercise Repetition Counting

**Implementation completed so far**
- Set up the MediaPipe Pose-based prototype approach.
- Implemented joint-angle and repetition-state-machine logic.
- Identified the REHAB26-ViewAngles research dataset and inspected its metadata.
- Added dataset-inspection and unit-test checks.

**Verified status**
- Dataset metadata contains 1,665 annotated repetitions across 3 exercises and 5 participants.
- Metadata inspection and unit tests passed.
- A participant-independent model evaluation has **not** yet been completed.

**Next validation:** Evaluate repetition-count MAE/error and pose-landmark visibility using participant-independent splits. Do not describe this as 94% accuracy.

Project folder: [02-physiovision-ai](02-physiovision-ai/)

## Project 3 — Evidence-Grounded Factual and Controllable Text Summarization

**Implementation completed so far**
- Reviewed the supplied FACS research-paper method.
- Updated the implementation to use 250-character chunks with 50-character overlap.
- Added Sentence-Transformers MiniLM embeddings and FAISS top-5 evidence retrieval.
- Aligned the generator with BART-large-CNN and configurable generation length.
- Added lexical evidence-overlap confidence, a 60% warning threshold, and an explicitly simulated reward indicator.
- Updated the command-line app, evaluation script, dependencies, and project documentation.
- Added automated evidence-test checks.

**What is and is not verified**
- The paper reports 95% overall accuracy (190/200) and 94% hallucination-detection accuracy (47/50). These are **paper-reported figures**, not results independently reproduced by this repository.
- The repository's updated CNN/DailyMail summarization benchmark is still being executed in GitHub Actions. Its reproduced ROUGE/confidence results are pending.
- The reward indicator is not a trained reinforcement-learning agent.

**Next validation:** Finish the benchmark and report ROUGE and evidence-confidence measures separately. A 94% hallucination-detection result requires a properly labelled evaluation set.

Project folder: [03-evidence-grounded-summarization](03-evidence-grounded-summarization/)

## Project 4 — SMS Spam Detection with Proposed Serverless Deployment

**Implementation completed so far**
- Prepared the UCI SMS Spam Collection and removed exact duplicate messages.
- Built a TF-IDF + Logistic Regression classifier.
- Selected the classification threshold using validation data.
- Added an AWS Lambda/API Gateway serverless deployment blueprint.
- Added model evaluation and Lambda tests.

**Verified held-out results**
- Test examples: 1,032
- Accuracy: **97.58%**
- Spam precision: **86.52%**
- Spam recall: **95.31%**
- Spam F1: **90.71%**
- Macro F1: **94.66%**

**Current status:** Classifier evaluation and Lambda tests passed. The AWS deployment is a proposed blueprint; do not claim it is deployed to a live AWS account.

Project folder: [04-sms-spam-detection](04-sms-spam-detection/)

## Overall progress

| Project | Implementation | Automated validation | Main result status |
|---|---|---|---|
| 1. Complaint classification | Core model complete | Passed | Held-out metrics verified |
| 2. PhysioVision AI | Prototype and dataset inspection | Passed | Full participant-independent evaluation pending |
| 3. Evidence-grounded summarization | Paper-aligned FACS implementation | Evidence tests passed; benchmark running | Reproduced benchmark pending |
| 4. SMS spam detection | Core model and deployment blueprint complete | Passed | Held-out metrics verified |

## Reproducibility and responsible-use notes

- Results are dataset-specific and are not guarantees of real-world performance.
- The resume's 94% figure is not automatically assigned to every project. Only measured results are reported as verified.
- Paper-reported results are kept separate from repository-reproduced results.
- The rehabilitation prototype is not a medical device. The complaint-routing model is decision support and requires human review.
- Cite datasets and pretrained models in academic reports, respect their licenses, and avoid publishing personal data.
