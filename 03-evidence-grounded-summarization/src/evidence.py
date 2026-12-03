"""Select source sentences relevant to the whole document."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def select_evidence(text, top_k=5):
    sentences = split_sentences(text)
    if not sentences:
        return []
    if len(sentences) <= top_k:
        return sentences
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([text, *sentences])
    scores = cosine_similarity(matrix[1:], matrix[0]).ravel()
    chosen = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)[:top_k]
    return [sentences[i] for i in sorted(chosen)]
