"""Command-line interface for the FACS summarization framework."""
import argparse
from pathlib import Path

from src.summarizer import DEFAULT_MODEL, summarize


def main():
    parser = argparse.ArgumentParser(description="FACS evidence-grounded summarizer")
    parser.add_argument("--text-file", required=True)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--max-new-tokens", type=int, default=150)
    parser.add_argument("--min-length", type=int, default=50)
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    source = Path(args.text_file).read_text(encoding="utf-8")
    result = summarize(
        source,
        model_name=args.model,
        max_new_tokens=args.max_new_tokens,
        min_length=args.min_length,
        evidence_count=args.top_k,
    )
    print("\nSUMMARY\n" + result["summary"])
    print("\nRETRIEVED SOURCE CONTEXT")
    for index, chunk in enumerate(result["evidence_sentences"], start=1):
        print(f"{index}. {chunk}")
    print(f"\nWord-overlap confidence: {result['confidence_score']:.2f}%")
    print(f"Warning threshold: {result['confidence_threshold']:.0f}%")
    if result["warning"]:
        print("WARNING: Low lexical-overlap confidence; review the summary against the source.")
    print("Simulated reward:", result["simulated_reward"])
    print("Note: the reward is simulated; no reinforcement-learning agent is trained.")


if __name__ == "__main__":
    main()
