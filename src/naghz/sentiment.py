"""Lexicon-based sentiment analysis for Persian text.

This module implements a simple lexicon-based sentiment classifier. It
associates sentiment scores with individual words, handles basic negation and
intensifiers and returns an overall label and numeric score.
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from typing import Dict, List, Tuple

from .normalizer import Normalizer
from .tokenizer import Tokenizer
from .stemmer import lemma_word, stem_word

_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


@lru_cache(maxsize=1)
def _load_lexicon() -> Dict[str, float]:
    """Load sentiment lexicon from JSON file and cache it."""
    path = os.path.join(_DATA_DIR, "sentiment_lexicon.json")
    with open(path, "r", encoding="utf-8") as f:
        # Convert values to floats for generality
        data: Dict[str, float] = json.load(f)
    return data


def _get_negation_words() -> List[str]:
    """List of Persian negation particles."""
    return ["نه", "ن", "نیست", "نمی", "نمی‌", "بی"]


def _get_intensifiers() -> List[str]:
    """List of Persian intensifiers that increase sentiment strength."""
    return ["خیلی", "بسیار", "زیاد", "واقعا", "شدیدا"]


def analyze_sentiment(text: str, mode: str = "lexicon") -> Dict[str, object]:
    """Analyze the sentiment of the given text using a lexicon-based approach.

    Parameters
    ----------
    text : str
        Input string to analyse.
    mode : str, optional
        Currently only ``"lexicon"`` is supported; reserved for future methods.

    Returns
    -------
    dict
        A dictionary with the keys ``label`` (``positive``/``negative``/``neutral``)
        and ``score`` (a float indicating the strength and polarity of the text).
    """
    if mode != "lexicon":
        raise ValueError("Only lexicon-based sentiment analysis is implemented")

    normalizer = Normalizer()
    tokenizer = Tokenizer()
    lexicon = _load_lexicon()
    negations = _get_negation_words()
    intensifiers = _get_intensifiers()

    def _lookup_sentiment(token: str) -> float:
        """Look up the sentiment score for a token.

        This helper attempts several fallbacks: direct lookup in the lexicon,
        lemma lookup (for verbs), and simple stemming.  The first non‑zero
        score encountered is returned.  If the token is not found, 0.0 is
        returned.
        """
        # Direct lookup
        val = lexicon.get(token, 0.0)
        if val:
            return val
        # Try lemma form (use verb lemma dictionary)
        lemma = lemma_word(token)
        if lemma != token:
            val = lexicon.get(lemma, 0.0)
            if val:
                return val
        # Try stem
        stem = stem_word(token)
        if stem != token:
            val = lexicon.get(stem, 0.0)
            if val:
                return val
        return 0.0

    # Preprocess text: normalise to remove diacritics and unify digits etc.
    clean = normalizer.normalize(text)
    tokens = tokenizer.tokenize_words(clean)
    score = 0.0
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        # Skip empty or whitespace tokens (should not occur with our tokenizer)
        if not tok or tok.isspace():
            i += 1
            continue
        # Handle negation followed by a sentiment word
        if tok in negations and i + 1 < len(tokens):
            next_tok = tokens[i + 1]
            val = _lookup_sentiment(next_tok)
            if val != 0.0:
                # Invert the polarity
                score -= val
                i += 2
                continue
        # Handle intensifier followed by a sentiment word
        if tok in intensifiers and i + 1 < len(tokens):
            next_tok = tokens[i + 1]
            val = _lookup_sentiment(next_tok)
            if val != 0.0:
                # Double the sentiment for intensifier
                score += 2 * val
                i += 2
                continue
        # Normal token
        val = _lookup_sentiment(tok)
        score += val
        i += 1
    # Determine label
    if score > 0:
        label = "positive"
    elif score < 0:
        label = "negative"
    else:
        label = "neutral"
    return {"label": label, "score": score}