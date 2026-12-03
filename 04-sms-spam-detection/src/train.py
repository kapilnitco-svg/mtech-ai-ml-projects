"""Train and evaluate an SMS spam classifier."""
import json
from pathlib import Path
import joblib
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report,
    ConfusionMatrixDisplay, f1_score, precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def main():
    source = Path("data/SMSSpamCollection")
    if not source.exists():
        raise SystemExit("Dataset missing. Run: python src/download_data.py")
    df = pd.read_csv(source, sep="\t", header=None, names=["label", "text"], quoting=3)
    df = df.dropna()
    df["label"] = df.label.map({"ham": 0, "spam": 1})
    df = df.dropna(subset=["label"])
    X_train, X_test, y_train, y_test = train_test_split(
        df.text.astype(str), df.label.astype(int), test_size=0.2,
        random_state=42, stratify=df.label.astype(int))
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2,
                                  strip_accents="unicode", sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    out = Path("artifacts")
    out.mkdir(exist_ok=True)
    joblib.dump(model, out / "spam_pipeline.joblib")
    metrics = {
        "rows": int(len(df)), "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
        "accuracy": float(accuracy_score(y_test, pred)),
        "spam_precision": float(precision_score(y_test, pred, pos_label=1, zero_division=0)),
        "spam_recall": float(recall_score(y_test, pred, pos_label=1, zero_division=0)),
        "spam_f1": float(f1_score(y_test, pred, pos_label=1, zero_division=0)),
        "macro_f1": float(f1_score(y_test, pred, average="macro", zero_division=0)),
        "classification_report": classification_report(y_test, pred, target_names=["ham", "spam"], output_dict=True, zero_division=0),
    }
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["ham", "spam"])
    plt.tight_layout()
    plt.savefig(out / "confusion_matrix.png", dpi=160)
    plt.close()
    print(json.dumps({k:v for k,v in metrics.items() if k != "classification_report"}, indent=2))


if __name__ == "__main__":
    main()
