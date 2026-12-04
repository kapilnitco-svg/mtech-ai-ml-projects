"""FACS: retrieval-grounded, length-controllable abstractive summarization.

Implements the paper's MiniLM + FAISS retrieval, BART-large-CNN generation,
word-overlap confidence score, and simulated (not trained) reward signal.
"""
from functools import lru_cache
import re

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import pipeline

CHUNK_SIZE = 250
CHUNK_OVERLAP = 50
TOP_K = 5
CONFIDENCE_THRESHOLD = 60.0
DEFAULT_MODEL = "facebook/bart-large-cnn"
DEFAULT_EMBEDDER = "sentence-transformers/all-MiniLM-L6-v2"


def split_into_chunks(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into overlapping character chunks as described in the paper."""
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0")
    cleaned = " ".join(text.split())
    if not cleaned:
        return []
    chunks = []
    step = chunk_size - overlap
    for start in range(0, len(cleaned), step):
        chunk = cleaned[start:start + chunk_size].strip()
        if chunk:
            chunks.append(chunk)
        if start + chunk_size >= len(cleaned):
            break
    return chunks


def word_overlap_confidence(summary, context):
    """Paper's set-based word overlap confidence, expressed as a percentage."""
    summary_words = set(re.findall(r"\b\w+\b", summary.lower()))
    context_words = set(re.findall(r"\b\w+\b", context.lower()))
    if not summary_words:
        return 0.0
    return 100.0 * len(summary_words & context_words) / len(summary_words)


@lru_cache(maxsize=2)
def get_embedder(model_name=DEFAULT_EMBEDDER):
    return SentenceTransformer(model_name)


@lru_cache(maxsize=2)
def get_pipeline(model_name=DEFAULT_MODEL):
    return pipeline("summarization", model=model_name)


def retrieve_context(text, query="summarize the document", top_k=TOP_K,
                     embedder_name=DEFAULT_EMBEDDER):
    """Build an inner-product FAISS index over normalized MiniLM chunk vectors."""
    chunks = split_into_chunks(text)
    if not chunks:
        return [], ""
    embedder = get_embedder(embedder_name)
    vectors = embedder.encode(chunks, convert_to_numpy=True, normalize_embeddings=True)
    vectors = np.asarray(vectors, dtype="float32")
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    query_vector = embedder.encode(
        [query], convert_to_numpy=True, normalize_embeddings=True
    )
    query_vector = np.asarray(query_vector, dtype="float32")
    count = min(max(1, int(top_k)), len(chunks))
    _, indices = index.search(query_vector, count)
    selected = [chunks[int(i)] for i in indices[0] if int(i) >= 0]
    return selected, "\n".join(selected)


def summarize(text, model_name=DEFAULT_MODEL, max_new_tokens=150,
              min_length=50, evidence_count=TOP_K, query="summarize the document"):
    """Generate a BART summary from retrieved source context and score its overlap."""
    if not text or not text.strip():
        raise ValueError("Input text must not be empty")
    if max_new_tokens <= 0 or min_length < 0 or min_length >= max_new_tokens:
        raise ValueError("Require 0 <= min_length < max_new_tokens")

    evidence_chunks, context = retrieve_context(text, query, evidence_count)
    if not context:
        raise ValueError("No source chunks were available for summarization")

    generator = get_pipeline(model_name)
    generated = generator(
        context,
        max_new_tokens=max_new_tokens,
        min_length=min_length,
        num_beams=6,
        length_penalty=1.2,
        do_sample=False,
        truncation=True,
    )[0]["summary_text"]

    confidence = word_overlap_confidence(generated, context)
    reward = 1 if confidence > CONFIDENCE_THRESHOLD else 0
    return {
        "summary": generated,
        "evidence_sentences": evidence_chunks,
        "retrieved_context": context,
        "model": model_name,
        "embedding_model": DEFAULT_EMBEDDER,
        "retrieval_top_k": len(evidence_chunks),
        "confidence_score": round(confidence, 2),
        "confidence_threshold": CONFIDENCE_THRESHOLD,
        "warning": confidence < CONFIDENCE_THRESHOLD,
        "simulated_reward": reward,
        "reinforcement_learning_trained": False,
    }
