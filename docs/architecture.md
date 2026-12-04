# System Architecture

This document describes the current implementation paths. Dashed or proposed cloud components are design targets, not claims of live deployment.

## 1. Government complaint classification

```mermaid
flowchart TD
    A[NYC 311 labelled records] --> B[Text preparation]
    B --> C[TF-IDF vectorization]
    C --> D[Linear SVM classifier]
    D --> E[Predicted agency]
    E --> F[Held-out metrics and confusion matrix]
    E --> G[CLI / Streamlit demo]
    G --> H[Human review]
```

The current benchmark combines published complaint type and descriptor fields and predicts the responding NYC agency. It is not a model validated on Indian free-form complaint narratives.

## 2. PhysioVision AI

```mermaid
flowchart TD
    A[Webcam or video] --> B[Frame processing]
    B --> C[MediaPipe Pose landmarks]
    C --> D[Joint-angle calculation]
    D --> E[Threshold-based repetition state machine]
    E --> F[Repetition count overlay]
    C --> G[Landmark visibility checks]
    H[Manual repetition annotations] --> I[Count error and agreement evaluation]
    F --> I
```

The prototype supports curl and squat movement logic. The planned benchmark must separate participants across evaluation splits. This is an educational prototype, not a clinical tool.

## 3. Evidence-grounded summarization (FACS)

```mermaid
flowchart TD
    A[Source article] --> B[250-character chunks / 50 overlap]
    B --> C[MiniLM sentence embeddings]
    C --> D[FAISS similarity index]
    D --> E[Top-5 evidence chunks]
    E --> F[BART-large-CNN generation]
    F --> G[Generated summary]
    E --> H[Lexical overlap confidence]
    G --> H
    H --> I{Below 60 percent?}
    I -->|Yes| J[Show evidence warning]
    I -->|No| K[Show confidence signal]
    G --> L[ROUGE evaluation against reference]
```

The lexical overlap score is a heuristic, not proof of factual entailment. The threshold reward is simulated; no reinforcement-learning agent is trained in this implementation.

## 4. SMS spam detection

```mermaid
flowchart TD
    A[UCI SMS messages] --> B[Text preprocessing]
    B --> C[TF-IDF vectorization]
    C --> D[Logistic Regression]
    D --> E[Spam probability and threshold]
    E --> F[Spam / ham prediction]
    F --> G[Held-out metrics and confusion matrix]
    F -. proposed deployment .-> H[API Gateway]
    H -. IAM authorization .-> I[AWS Lambda]
```

The AWS SAM template is a deployment blueprint. A live AWS deployment has not been claimed.

## Common model-development workflow

1. Identify dataset provenance, licence, schema, and intended population.
2. Validate data quality and labels.
3. Separate training, validation, and test data.
4. Fit preprocessing and models using training data only.
5. Use validation data for model/threshold selection.
6. Evaluate once on held-out test data and save metrics.
7. Inspect class-level errors and document limitations.
8. Package a reproducible demo and deployment assumptions.

## Evaluation is task-specific

- Classification: accuracy, precision, recall, F1, confusion matrix.
- Repetition counting: count MAE/error, agreement, and landmark visibility.
- Summarization: ROUGE plus separately validated factuality/hallucination assessment.

Scores across these different tasks are not directly comparable.
