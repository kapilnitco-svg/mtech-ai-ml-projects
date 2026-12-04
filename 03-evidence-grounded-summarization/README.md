# Evidence-Grounded Abstractive Text Summarization

A research prototype that first selects source sentences as evidence, then generates a shorter abstractive summary with a pretrained sequence-to-sequence model. It exposes controls for summary length and returns the selected evidence alongside the generated text.

## Setup
Python 3.10 or 3.11 recommended.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py --text-file examples/article.txt --max-length 100
```
The first run downloads the configured Hugging Face model and may require substantial disk space and memory. Use `--model` to choose another compatible summarization model.

## Method
1. Split the input into sentences.
2. Rank sentences against the full document using TF-IDF cosine similarity.
3. Return the top evidence sentences.
4. Generate a length-controlled abstractive summary from the selected evidence sentences (the evidence shown is the actual generation input).
5. Compute ROUGE when reference summaries are supplied to the evaluation script.

## Evidence and limitations
TF-IDF evidence selection is a relevance heuristic, not proof that every generated claim is entailed by the source. The generator is given only the selected evidence sentences, but this still does not guarantee factual consistency. ROUGE measures lexical overlap, not factual correctness. For a serious factual-consistency study, annotate claim-level support and evaluate with human review plus a validated entailment/factuality protocol. The 94% in the resume is not independently established by this implementation; do not report it as a measured result without a reproducible evaluation.

## Evaluate
Prepare a CSV with `article` and `reference_summary` columns:
```bash
python evaluate.py --csv data/evaluation.csv --limit 50
```


## Reproducible public benchmark

The repository includes a downloader for a small sample of the CNN/DailyMail 3.0.0 test split and a script that records ROUGE-1, ROUGE-2, and ROUGE-L precision/recall/F1 as JSON:
```bash
pip install -r requirements.txt
python src/download_benchmark.py --limit 30
python evaluate.py --csv data/cnn_dailymail_sample.csv --limit 30
```
The GitHub Actions workflow runs this benchmark on 30 examples and uploads the resulting metrics as an artifact. The sample is fetched at run time; raw articles are not committed to this repository. ROUGE is only a lexical-overlap measure. It does not establish factual consistency or semantic faithfulness; claim-level support still requires a separate validated evaluation and human review. The 94% figure in the resume remains unverified for this project.


## Initial measured benchmark (GitHub Actions, 2026-12-04)

The first automated run evaluated 30 examples from the CNN/DailyMail 3.0.0 test split using `sshleifer/distilbart-cnn-12-6` and the current evidence-selection pipeline. Mean ROUGE F1 scores:

| Metric | F1 |
|---|---:|
| ROUGE-1 | 31.14% |
| ROUGE-2 | 11.33% |
| ROUGE-L | 22.91% |

This is a small initial sample, not a final benchmark. ROUGE scores are not accuracy percentages and do not measure factual faithfulness. The run artifact is available [here](https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/runs/47251797152/artifacts/15801366566). A larger test sample and separate claim-support review are needed before making stronger quality claims.
