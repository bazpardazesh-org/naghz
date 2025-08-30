"""Extractive summarisation using a simple TextRank-inspired algorithm.

This module implements a light-weight extractive summarisation function that
selects the most salient sentences from a passage of Persian text. It
constructs a graph of sentence similarities based on term overlap, then
runs a simplified PageRank algorithm to rank the sentences. The top
``k`` sentences (default 3) are returned in their original order.

Note that this implementation is intentionally compact and uses only
standard library modules plus ``numpy``. For more robust summarisation,
external libraries or machine learning models should be used.
"""

from __future__ import annotations

import math
import os
from typing import Dict, List

import numpy as np

from .normalizer import Normalizer
from .tokenizer import Tokenizer
from .stemmer import stem_word


def _load_stopwords() -> List[str]:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "stopwords.txt")
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def _sentence_tokenize(text: str, tokenizer: Tokenizer) -> List[str]:
    return tokenizer.tokenize_sentences(text)


def _word_tokenize(text: str, tokenizer: Tokenizer) -> List[str]:
    return tokenizer.tokenize_words(text)


def _sentence_vectors(sentences: List[str], stopwords: List[str], tokenizer: Tokenizer) -> List[Dict[str, float]]:
    """Convert each sentence into a bag-of-words vector (as a dictionary).

    Words are stemmed and lowercased. Stopwords are ignored. Frequencies are
    normalised by sentence length.
    """
    vectors: List[Dict[str, float]] = []
    for sent in sentences:
        counts: Dict[str, int] = {}
        tokens = tokenizer.tokenize_words(sent)
        for tok in tokens:
            tok_low = tok.lower()
            stem = stem_word(tok_low)
            if stem in stopwords or not stem or stem in ",!?؛؟." or stem.isdigit():
                continue
            counts[stem] = counts.get(stem, 0) + 1
        total = sum(counts.values()) or 1
        vec: Dict[str, float] = {w: c / total for w, c in counts.items()}
        vectors.append(vec)
    return vectors


def _similarity(vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
    """Compute cosine similarity between two sparse vectors represented as dicts."""
    # Intersection of words
    common = set(vec1.keys()) & set(vec2.keys())
    if not common:
        return 0.0
    num = sum(vec1[w] * vec2[w] for w in common)
    sum1 = sum(v * v for v in vec1.values())
    sum2 = sum(v * v for v in vec2.values())
    denom = math.sqrt(sum1) * math.sqrt(sum2)
    if denom == 0:
        return 0.0
    return num / denom


def summarize(text: str, sentences: int = 3) -> List[str]:
    """Summarise a Persian text by returning the most important sentences.

    Parameters
    ----------
    text : str
        Input text to summarise.
    sentences : int, optional
        Number of sentences to include in the summary (default 3).

    Returns
    -------
    list of str
        A list of the selected sentences in their original order.
    """
    normalizer = Normalizer()
    tokenizer = Tokenizer()
    # Normalise to simplify further processing
    clean = normalizer.normalize(text)
    sents = _sentence_tokenize(clean, tokenizer)
    if not sents:
        return []
    stopwords = _load_stopwords()
    # Precompute vectors
    vecs = _sentence_vectors(sents, stopwords, tokenizer)
    n = len(sents)
    if n == 1:
        return sents
    # Build similarity matrix
    sim = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1, n):
            val = _similarity(vecs[i], vecs[j])
            sim[i, j] = val
            sim[j, i] = val
    # Build adjacency list for PageRank
    damping = 0.85
    scores = np.ones(n, dtype=float)
    # Degree of each node: number of connections with non-zero similarity
    degrees = np.sum(sim > 0, axis=1)
    # Avoid division by zero
    degrees[degrees == 0] = 1
    # Iterate until convergence or max iterations
    for _ in range(30):
        prev = scores.copy()
        for i in range(n):
            incoming = 0.0
            for j in range(n):
                if sim[j, i] > 0:
                    incoming += prev[j] / degrees[j]
            scores[i] = (1 - damping) + damping * incoming
        # Normalise scores
        scores /= scores.sum() or 1
        # Stop if converged
        if np.linalg.norm(scores - prev) < 1e-5:
            break
    # Select top-k sentences
    k = max(1, min(sentences, n))
    ranked_idx = np.argsort(-scores)[:k]
    # Sort selected sentences by their original position
    ranked_idx.sort()
    summary = [sents[i] for i in ranked_idx.tolist()]
    return summary