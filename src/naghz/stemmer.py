"""A simple rule-based stemmer and lemmatiser for Persian.

This module provides two basic functions:

* :func:`stem_word` removes common suffixes from a single word.
* :func:`lemma_word` looks up verbs in a small lemma dictionary and applies
  heuristic rules to reduce inflected forms to their infinitive.

These routines are intentionally minimal and serve as a placeholder until a
more sophisticated stemmer or lemmatiser is integrated. They are useful for
lightweight preprocessing tasks such as sentiment analysis and text
similarity.
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from typing import Dict


_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


@lru_cache(maxsize=1)
def _load_verb_lemmas() -> Dict[str, str]:
    """Load verb lemma dictionary from disk once and cache it."""
    path = os.path.join(_DATA_DIR, "verb_lemmas.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def stem_word(word: str) -> str:
    """Apply simple stemming rules to a Persian word.

    The stemmer strips a handful of common Persian suffixes used for pluralisation
    and comparative forms. It does not handle irregular forms or extensive
    morphology and should therefore be used cautiously.

    Parameters
    ----------
    word : str
        The word to stem.

    Returns
    -------
    str
        The stemmed word.
    """
    # Suffixes ordered longest first to prevent partial stripping
    suffixes = ["ترین", "تر", "های", "ها", "ان", "ات", "ین", "ی"]
    for suf in suffixes:
        if word.endswith(suf) and len(word) > len(suf):
            return word[: -len(suf)]
    return word


def lemma_word(word: str) -> str:
    """Return the lemma of the given word.

    If the word is found in the verb lemma dictionary, return its base form.
    Otherwise, apply simple stripping of common verb affixes (prefixes and
    suffixes) and return the result. This function is deliberately simplistic and
    does not reflect the full complexity of Persian morphology.
    """
    verb_lemmas = _load_verb_lemmas()
    if word in verb_lemmas:
        return verb_lemmas[word]
    # Strip common verb prefixes
    prefixes = ["می‌", "می", "نمی‌", "نمی"]
    for pre in prefixes:
        if word.startswith(pre) and len(word) > len(pre):
            word = word[len(pre) :]
            break
    # Strip common verb suffixes denoting person/number
    suffixes = ["م", "ی", "د", "یم", "ید", "ند"]
    for suf in suffixes:
        if word.endswith(suf) and len(word) > len(suf):
            word = word[: -len(suf)]
            break
    return word