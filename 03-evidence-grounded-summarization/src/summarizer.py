"""Abstractive summary generated from selected source evidence."""
from functools import lru_cache
from transformers import pipeline
from src.evidence import select_evidence


@lru_cache(maxsize=2)
def get_pipeline(model_name):
    return pipeline("summarization", model=model_name)


def summarize(text, model_name="sshleifer/distilbart-cnn-12-6",
              max_length=100, min_length=25, evidence_count=5):
    if not text or not text.strip():
        raise ValueError("Input text must not be empty")
    if min_length >= max_length:
        raise ValueError("min_length must be less than max_length")
    evidence = select_evidence(text, evidence_count)
    if not evidence:
        raise ValueError("No source sentences were available for summarization")

    # Generate from the selected source sentences rather than the entire
    # document. This makes the displayed evidence the actual model input.
    evidence_text = " ".join(evidence)
    generator = get_pipeline(model_name)
    result = generator(evidence_text, max_length=max_length,
                       min_length=min_length, do_sample=False,
                       truncation=True)
    return {
        "summary": result[0]["summary_text"],
        "evidence_sentences": evidence,
        "model": model_name,
        "generation_input": "selected_evidence_sentences",
    }
