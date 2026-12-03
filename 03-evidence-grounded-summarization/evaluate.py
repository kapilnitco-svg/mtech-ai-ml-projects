"""Compute ROUGE on a labelled article/reference-summary CSV."""
import argparse
import pandas as pd
from rouge_score import rouge_scorer
from src.summarizer import summarize


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    parser.add_argument("--model", default="sshleifer/distilbart-cnn-12-6")
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()
    df = pd.read_csv(args.csv).dropna(subset=["article", "reference_summary"])
    if args.limit:
        df = df.head(args.limit)
    if df.empty:
        raise SystemExit("No valid evaluation rows found. CSV needs article and reference_summary columns.")

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)
    scores = []
    for _, row in df.iterrows():
        generated = summarize(str(row.article), model_name=args.model)["summary"]
        scores.append(scorer.score(str(row.reference_summary), generated))
    for metric in ["rouge1", "rouge2", "rougeL"]:
        print(metric, "precision", sum(s[metric].precision for s in scores) / len(scores))
        print(metric, "recall", sum(s[metric].recall for s in scores) / len(scores))
        print(metric, "fmeasure", sum(s[metric].fmeasure for s in scores) / len(scores))
    print("Evaluated examples:", len(scores))
    print("ROUGE is not a factual-consistency or semantic-faithfulness score.")


if __name__ == "__main__":
    main()
