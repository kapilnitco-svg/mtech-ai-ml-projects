"""Train, tune a decision threshold on validation data, then test SMS spam."""
import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, ConfusionMatrixDisplay,
    f1_score, precision_score, recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def build_model():
    return Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2), min_df=2,
            strip_accents="unicode", sublinear_tf=True,
        )),
        ("classifier", LogisticRegression(
            max_iter=2000, class_weight="balanced", random_state=42,
        )),
    ])


def main():
    source = Path("data/SMSSpamCollection")
    if not source.exists():
        raise SystemExit("Dataset missing. Run: python src/download_data.py")

    raw = pd.read_csv(source, sep="\t", header=None, names=["label", "text"],
                      quoting=3, encoding="utf-8")
    df = raw.dropna().copy()
    df["label"] = df["label"].map({"ham": 0, "spam": 1})
    df["text"] = df["text"].astype(str).str.strip()
    df = df.dropna(subset=["label"])
    df = df[df["text"] != ""]

    conflicting = df.groupby("text")["label"].nunique()
    ambiguous = set(conflicting[conflicting > 1].index)
    ambiguous_removed = len(ambiguous)
    df = df[~df["text"].isin(ambiguous)]
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["label", "text"]).reset_index(drop=True)
    duplicates_removed = before_dedup - len(df)

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"].astype(int), test_size=0.2,
        random_state=42, stratify=df["label"].astype(int),
    )
    X_fit, X_val, y_fit, y_val = train_test_split(
        X_train, y_train, test_size=0.2,
        random_state=43, stratify=y_train,
    )

    # Choose the probability threshold on validation data only.
    tuning_model = build_model()
    tuning_model.fit(X_fit, y_fit)
    val_prob = tuning_model.predict_proba(X_val)[:, 1]
    candidates = []
    for threshold in np.arange(0.20, 0.81, 0.01):
        val_pred = (val_prob >= threshold).astype(int)
        precision = precision_score(y_val, val_pred, zero_division=0)
        recall = recall_score(y_val, val_pred, zero_division=0)
        f1 = f1_score(y_val, val_pred, zero_division=0)
        candidates.append((f1, precision, recall, float(threshold)))
    eligible = [x for x in candidates if x[2] >= 0.90]
    best = max(eligible or candidates, key=lambda x: (x[0], x[1]))
    threshold = best[3]

    # Refit on all training rows; keep the test set untouched until this point.
    model = build_model()
    model.fit(X_train, y_train)
    test_prob = model.predict_proba(X_test)[:, 1]
    pred = (test_prob >= threshold).astype(int)

    out = Path("artifacts")
    out.mkdir(exist_ok=True)
    joblib.dump({"model": model, "threshold": threshold}, out / "spam_pipeline.joblib")
    metrics = {
        "raw_rows_parsed": int(len(raw)),
        "clean_rows": int(len(df)),
        "exact_duplicates_removed": int(duplicates_removed),
        "ambiguous_messages_removed": int(ambiguous_removed),
        "train_rows": int(len(X_train)),
        "validation_rows": int(len(X_val)),
        "test_rows": int(len(X_test)),
        "selected_threshold_from_validation": threshold,
        "validation_spam_precision": best[1],
        "validation_spam_recall": best[2],
        "validation_spam_f1": best[0],
        "test_accuracy": float(accuracy_score(y_test, pred)),
        "test_spam_precision": float(precision_score(y_test, pred, zero_division=0)),
        "test_spam_recall": float(recall_score(y_test, pred, zero_division=0)),
        "test_spam_f1": float(f1_score(y_test, pred, zero_division=0)),
        "test_macro_f1": float(f1_score(y_test, pred, average="macro", zero_division=0)),
        "classification_report": classification_report(
            y_test, pred, target_names=["ham", "spam"],
            output_dict=True, zero_division=0,
        ),
    }
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["ham", "spam"])
    plt.tight_layout()
    plt.savefig(out / "confusion_matrix.png", dpi=160)
    plt.close()
    print(json.dumps({k: v for k, v in metrics.items() if k != "classification_report"}, indent=2))


if __name__ == "__main__":
    main()
