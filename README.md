# M.Tech AI/ML Projects

Four academic AI/ML implementations based on the project themes in my resume.

| Project | Core approach | Evaluation focus |
|---|---|---|
| 1. Government Complaint Classification | TF-IDF + Linear SVM, department routing | Accuracy, macro precision/recall/F1, confusion matrix |
| 2. PhysioVision AI | MediaPipe Pose landmarks, joint angles, repetition state machine | Repetition-count MAE/error rate, landmark visibility |
| 3. Evidence-Grounded Summarization | MiniLM embeddings + FAISS retrieval + BART-large-CNN (FACS paper method) | ROUGE, lexical confidence, and separately annotated hallucination-detection precision/recall/accuracy |
| 4. SMS Spam Detection | TF-IDF + Logistic Regression, AWS Lambda/API Gateway blueprint | Accuracy, spam precision/recall/F1, confusion matrix |

## Reproducibility and result integrity

The resume lists 94% reported accuracy for these projects. This repository does **not** treat that number as independently verified. Results must be generated from the documented datasets and evaluation procedures. Synthetic demo data is for pipeline smoke tests only. Pose estimation and summarization require task-appropriate measures rather than a generic accuracy score.

## Project folders

- `01-government-complaint-classification/`
- `02-physiovision-ai/`
- `03-evidence-grounded-summarization/`
- `04-sms-spam-detection/`

Each folder contains its own README and run instructions. Start with the project README before installing dependencies.

## Academic and responsible-use notes

Use lawful datasets, remove personal information, cite dataset/model sources in reports, and include limitations. The rehabilitation prototype is not a medical device. The government routing model is decision support and requires human review. The AWS API blueprint uses IAM authorization.

## Current measured benchmarks (2026-12-04)

| Project | Dataset / held-out size | Key held-out results | Interpretation |
|---|---|---|---|
| Government complaint routing | NYC 311 benchmark; 179 test rows | Accuracy 93.85%; macro F1 95.39% | Macro F1 exceeds 94%; accuracy is slightly below 94%. US benchmark with complaint type + descriptor fields, not Indian free-form complaints. |
| SMS spam detection | UCI SMS; 1,032 test rows | Accuracy 97.58%; spam precision 86.52%; spam recall 95.31%; spam F1 90.71%; macro F1 94.66% | Accuracy and macro F1 exceed 94%, but spam precision/F1 do not. |
| PhysioVision AI | REHAB26-ViewAngles metadata inspected; 1,665 annotation rows | Model evaluation pending | Must use participant-independent repetition-count error/agreement and pose visibility, not generic classification accuracy. |
| Evidence-grounded summarization | User's FACS research paper + CNN/DailyMail test sample | Paper reports 95% overall accuracy (190/200) and 94% hallucination-detection accuracy (47/50); repository reproduction pending | The paper's 94% is hallucination-detection accuracy, not general summary accuracy. ROUGE and factuality require separate evaluation. Current implementation has been aligned to the paper's MiniLM + FAISS + BART-large-CNN method; automated validation is running. |

The figures above are dataset-specific and are not guarantees of real-world performance. Paper-reported values are explicitly distinguished from independently reproduced repository results. Detailed methodology and artifacts are in the relevant project READMEs.
