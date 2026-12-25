"""Train and evaluate a complaint-routing text classifier."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    ConfusionMatrixDisplay, f1_score, precision_score, recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/complaints.csv")
    parser.add_argument("--output", default="artifacts")
    parser.add_argument("--test-size", type=float, default=0.25)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args()

    data_path = Path(args.data)
    if not data_path.exists():
        raise SystemExit(f"Dataset not found: {data_path}")
    df = pd.read_csv(data_path)
    required = {"complaint_text", "department"}
    if not required.issubset(df.columns):
        raise SystemExit(f"CSV must contain columns: {sorted(required)}")
    df = df.dropna(subset=["complaint_text", "department"]).copy()
    df["complaint_text"] = df["complaint_text"].astype(str).str.strip()
    df["department"] = df["department"].astype(str).str.strip()
    df = df[(df.complaint_text != "") & (df.department != "")]
    if df.department.nunique() < 2:
        raise SystemExit("At least two department classes are required.")
    counts = df.department.value_counts()
    # Stratify only when every class can appear in both partitions. Small
    # downloaded samples can contain singleton departments; in that case use
    # a reproducible unstratified split rather than failing the whole CI job.
    stratify = df.department if counts.min() >= 2 else None
    if stratify is None:
        print("Warning: rare department class found; using reproducible unstratified split.")
    X_train, X_test, y_train, y_test = train_test_split(
        df.complaint_text, df.department, test_size=args.test_size,
        random_state=args.random_state, stratify=stratify,
    )
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1,
                                  strip_accents="unicode", sublinear_tf=True)),
        ("classifier", LinearSVC(class_weight="balanced", random_state=args.random_state)),
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output / "complaint_model.joblib")
    metrics = {
        "dataset": str(data_path),
        "dataset_rows_after_cleaning": int(len(df)),
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "classes": sorted(df.department.unique().tolist()),
        "accuracy": float(accuracy_score(y_test, predictions)),
        "macro_precision": float(precision_score(y_test, predictions, average="macro", zero_division=0)),
        "macro_recall": float(recall_score(y_test, predictions, average="macro", zero_division=0)),
        "macro_f1": float(f1_score(y_test, predictions, average="macro", zero_division=0)),
        "classification_report": classification_report(y_test, predictions, zero_division=0, output_dict=True),
    }
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    labels = sorted(df.department.unique())
    display = ConfusionMatrixDisplay(
        confusion_matrix(y_test, predictions, labels=labels), display_labels=labels
    )
    fig, ax = plt.subplots(figsize=(10, 8))
    display.plot(ax=ax, xticks_rotation=45, colorbar=False)
    fig.tight_layout()
    fig.savefig(output / "confusion_matrix.png", dpi=160)
    plt.close(fig)
    print(json.dumps({k: v for k, v in metrics.items() if k != "classification_report"}, indent=2))
    print(f"Saved model and evaluation artifacts to {output}")


if __name__ == "__main__":
    main()
