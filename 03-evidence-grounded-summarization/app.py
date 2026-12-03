"""Command-line summarization application."""
import argparse
from pathlib import Path
from src.summarizer import summarize


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text-file", required=True)
    parser.add_argument("--model", default="sshleifer/distilbart-cnn-12-6")
    parser.add_argument("--max-length", type=int, default=100)
    parser.add_argument("--min-length", type=int, default=25)
    args = parser.parse_args()
    text = Path(args.text_file).read_text(encoding="utf-8")
    result = summarize(text, args.model, args.max_length, args.min_length)
    print("\nSUMMARY\n" + result["summary"])
    print("\nSELECTED SOURCE EVIDENCE")
    for index, sentence in enumerate(result["evidence_sentences"], start=1):
        print(f"{index}. {sentence}")
    print("\nModel:", result["model"])
    print("Evidence selection is a relevance aid, not a factuality guarantee.")


if __name__ == "__main__":
    main()
