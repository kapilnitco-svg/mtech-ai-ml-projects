# M.Tech AI/ML Projects

Four academic AI/ML implementations based on the project themes in my resume.

| Project | Core approach | Evaluation focus |
|---|---|---|
| 1. Government Complaint Classification | TF-IDF + Linear SVM, department routing | Accuracy, macro precision/recall/F1, confusion matrix |
| 2. PhysioVision AI | MediaPipe Pose landmarks, joint angles, repetition state machine | Repetition-count MAE/error rate, landmark visibility |
| 3. Evidence-Grounded Summarization | TF-IDF evidence selection + pretrained abstractive summarizer | ROUGE plus human factual-support review |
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
