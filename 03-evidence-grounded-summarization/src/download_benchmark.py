"""Download a small reproducible CNN/DailyMail evaluation sample."""
import argparse
from pathlib import Path

import pandas as pd
from datasets import load_dataset


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--output", default="data/cnn_dailymail_sample.csv")
    args = parser.parse_args()
    if args.limit < 1:
        raise SystemExit("--limit must be at least 1")

    dataset = load_dataset(
        "abisee/cnn_dailymail",
        "3.0.0",
        split=f"test[:{args.limit}]",
        revision="96df5e6",  # Immutable Hugging Face dataset repository commit.
    )
    frame = pd.DataFrame({
        "article": dataset["article"],
        "reference_summary": dataset["highlights"],
    })
    frame = frame.dropna(subset=["article", "reference_summary"])
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output, index=False)
    print(f"Saved {len(frame)} examples to {output}")
    print("Dataset: CNN/DailyMail 3.0.0 test split; do not redistribute raw articles.")


if __name__ == "__main__":
    main()
