"""Evaluate generated summaries with ROUGE and save reproducible JSON metrics."""
import argparse
import json
from pathlib import Path

import pandas as pd
from rouge_score import rouge_scorer
from src.summarizer import summarize


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    parser.add_argument("--model", default="sshleifer/distilbart-cnn-12-6")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--output", default="artifacts/rouge_metrics.json")
    args = parser.parse_args()

    df = pd.read_csv(args.csv).dropna(subset=["article", "reference_summary"])
    if args.limit:
        df = df.head(args.limit)
    if df.empty:
        raise SystemExit("No valid evaluation rows found. CSV needs article and reference_summary columns.")

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)
    totals = {
        metric: {"precision": 0.0, "recall": 0.0, "fmeasure": 0.0}
        for metric in ["rouge1", "rouge2", "rougeL"]
    }
    for _, row in df.iterrows():
        generated = summarize(str(row.article), model_name=args.model)["summary"]
        scores = scorer.score(str(row.reference_summary), generated)
        for metric, values in scores.items():
            for key in ("precision", "recall", "fmeasure"):
                totals[metric][key] += float(getattr(values, key))

    metrics = {
        "dataset": "CNN/DailyMail 3.0.0 test split sample",
        "model": args.model,
        "evaluated_examples": int(len(df)),
        "rouge_average": {
            metric: {key: value / len(df) for key, value in values.items()}
            for metric, values in totals.items()
        },
        "interpretation": (
            "ROUGE measures lexical overlap with reference summaries; "
            "it is not a factual-consistency or semantic-faithfulness score."
        ),
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
