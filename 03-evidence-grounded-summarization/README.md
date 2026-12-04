# Fact-Aware Controllable Summarization (FACS)

Implementation of the paper **“An Evidence-Grounded Framework for Factual Consistency, Semantic Faithfulness, and Controllable Abstractive Text Summarization.”** This project implements the paper's retrieval-grounded BART pipeline and its interpretable word-overlap confidence signal.

## Paper-aligned method

1. **Chunking:** Normalize whitespace and split the input into overlapping character chunks (250 characters, 50-character overlap).
2. **Embedding and retrieval:** Encode chunks with `sentence-transformers/all-MiniLM-L6-v2`, normalize vectors, and index them with FAISS. Retrieve the top 5 chunks for the query “summarize the document.”
3. **Generation:** Feed retrieved context to `facebook/bart-large-cnn` with beam search (`num_beams=6`), length penalty 1.2, and user-controlled `max_new_tokens` / `min_length` (defaults 150 / 50).
4. **Confidence:** Calculate the percentage of unique summary words also present in the retrieved context. Warn when the score is below 60%.
5. **Reinforcement-inspired signal:** Return a binary simulated reward. As stated in the paper, this is not trained reinforcement learning; it is a threshold-based signal.

The overlap confidence is a lexical heuristic. A high score is not proof of semantic entailment or factual correctness. Human claim-level annotation or a validated factuality metric is needed to establish factual consistency.

## Run locally

Python 3.10 or 3.11 is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py --text-file examples/article.txt --max-new-tokens 150 --min-length 50 --top-k 5
```

The first run downloads the MiniLM embedding model and BART-large-CNN weights. This can require several GB of disk space and substantial RAM. A GPU is recommended for faster generation.

## Reproduce the benchmark

```bash
python src/download_benchmark.py --limit 30
python evaluate.py --csv data/cnn_dailymail_sample.csv --limit 30 --output artifacts/rouge_metrics.json
```

The benchmark reports ROUGE-1/2/L precision, recall, and F1, plus mean word-overlap confidence and the fraction of examples below the 60% warning threshold. ROUGE is not accuracy. Confidence is not an independently validated factuality label.

## Results reported in the research paper (not yet independently reproduced here)

The uploaded paper reports:
- On its climate-change document: ROUGE-1 F1 0.91, ROUGE-2 F1 0.85, and ROUGE-L F1 0.89.
- For its 200-sample evaluation: 190 correct and 10 incorrect, described as 95% overall accuracy. The paper does not fully specify the operational definition and annotation protocol for this “overall accuracy” in the reported table.
- For a separate 50-sample hallucination-detection evaluation: 47/50 correct (94% accuracy), precision 81.8%, and recall 90.0% at a 60% confidence threshold.
- On CNN/DailyMail, the paper reports ROUGE-1/2/L F1 of 43.92 / 21.05 / 40.85.

These are **values reported by the paper**, not results reproduced by this repository's current automated benchmark. In particular, the paper's 94% hallucination-detection accuracy is not the same as 94% summarization accuracy. Do not present either as independently reproduced until the dataset, labels, evaluation protocol, and outputs have been rerun and verified.

## Current automated benchmark

GitHub Actions runs a reproducible sample from the CNN/DailyMail 3.0.0 test split and uploads the JSON metrics as an artifact. The sample size is currently 30; this is a development smoke benchmark, not a replacement for the paper's 200-example evaluation. Compare the resulting ROUGE and confidence measures with the paper only when the evaluation settings are aligned.

## Project structure

- `src/summarizer.py`: MiniLM embeddings, FAISS retrieval, BART generation, confidence score, simulated reward.
- `app.py`: command-line interface.
- `evaluate.py`: ROUGE and confidence evaluation.
- `src/download_benchmark.py`: public CNN/DailyMail sample downloader.
- `tests/`: lightweight unit tests.
