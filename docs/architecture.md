# Repository Architecture

```text
M.Tech AI/ML Projects
|
+-- 01 Government Complaint Classification
|   +-- CSV labelled complaints
|   +-- text cleaning / TF-IDF
|   +-- Linear SVM classifier
|   +-- held-out metrics + confusion matrix
|   +-- CLI prediction + Streamlit demo
|
+-- 02 PhysioVision AI
|   +-- webcam / video frames
|   +-- MediaPipe Pose landmarks
|   +-- joint-angle calculation
|   +-- threshold state machine
|   +-- repetition count overlay
|
+-- 03 Evidence-Grounded Summarization
|   +-- source article
|   +-- TF-IDF evidence sentence ranking
|   +-- pretrained abstractive summarizer
|   +-- summary + selected evidence
|   +-- ROUGE evaluation on references
|
+-- 04 SMS Spam Detection
    +-- UCI SMS dataset
    +-- TF-IDF features
    +-- Logistic Regression
    +-- held-out classification metrics
    +-- Lambda + API Gateway (AWS IAM)
```

## Common workflow

1. Obtain and document an appropriate dataset.
2. Validate columns, labels, and missing values.
3. Split labelled data into training and held-out test sets.
4. Fit the model only on training data.
5. Evaluate once on the held-out test data and save metrics.
6. Inspect errors, limitations, and class-level performance.
7. Package the prediction path and document deployment assumptions.

The pose-estimation and summarization projects use different task-specific evaluation procedures; their scores should not be compared directly with classification accuracy.
