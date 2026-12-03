"""Abstractive summarization with accompanying extractive evidence."""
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
    generator = get_pipeline(model_name)
    result = generator(text.strip(), max_length=max_length,
                       min_length=min_length, do_sample=False,
                       truncation=True)
    return {
        "summary": result[0]["summary_text"],
        "evidence_sentences": select_evidence(text, evidence_count),
        "model": model_name,
    }
