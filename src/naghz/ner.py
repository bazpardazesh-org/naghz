"""Simple rule-based named entity recogniser for Persian text.

The :func:`recognize_entities` function attempts to extract PERSON, ORG and
LOC entities from the input text using a combination of look-up lists and
heuristic patterns. It is deliberately conservative to avoid false
positives. Each entity is returned as a tuple of the form
``(span, type, start, end)`` where ``span`` is the substring in the original
text, ``type`` is one of ``"PERSON"``, ``"ORG"`` or ``"LOC"``, and
``start``/``end`` are character offsets.
"""

from __future__ import annotations

import os
import re
from functools import lru_cache
from typing import Dict, List, Tuple

from .normalizer import Normalizer

_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


@lru_cache(maxsize=1)
def _load_list(filename: str) -> List[str]:
    path = os.path.join(_DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def _prepare_patterns(words: List[str]) -> List[re.Pattern]:
    patterns = []
    for w in words:
        # Escape special regex characters and ensure word boundaries
        escaped = re.escape(w)
        # Use positive lookahead/lookbehind to match word boundaries on Persian text
        pattern = re.compile(rf"(?<!\S){escaped}(?!\S)")
        patterns.append(pattern)
    return patterns


@lru_cache(maxsize=1)
def _get_name_patterns() -> List[re.Pattern]:
    return _prepare_patterns(_load_list("names.txt"))


@lru_cache(maxsize=1)
def _get_org_patterns() -> List[re.Pattern]:
    return _prepare_patterns(_load_list("org_keywords.txt"))


@lru_cache(maxsize=1)
def _get_loc_patterns() -> List[re.Pattern]:
    return _prepare_patterns(_load_list("locations.txt"))


def recognize_entities(text: str, fast: bool = True) -> List[Tuple[str, str, int, int]]:
    """Recognise named entities in Persian text.

    Parameters
    ----------
    text : str
        Input string to analyse.
    fast : bool, optional
        Currently unused. Reserved for future implementations of model-based
        entity recognition. When set to ``False`` in the future, heavier
        models could be loaded.

    Returns
    -------
    list of tuple
        List of entities with (span, type, start, end) fields.
    """
    normalizer = Normalizer()
    clean = normalizer.normalize(text)
    # We'll collect entities in a dict keyed by character span to avoid duplicates.
    # It is possible for an entity to match multiple patterns (e.g. a word that
    # appears in both the PERSON and ORG lists).  Storing them in a dict
    # ensures that each span appears only once with a single type (the first
    # matched type is retained).  Ordering of pattern sets (PERSON, ORG,
    # LOC) implies priority.
    entities_dict: Dict[Tuple[int, int], Tuple[str, str, int, int]] = {}

    # Helper to record an entity if it hasn't been seen at this span yet
    def _record(matches: List[re.Match], label: str) -> None:
        for m in matches:
            start, end = m.start(), m.end()
            if (start, end) not in entities_dict:
                span = m.group(0)
                entities_dict[(start, end)] = (span, label, start, end)

    # PERSON patterns have highest priority
    for pattern in _get_name_patterns():
        _record(list(pattern.finditer(clean)), "PERSON")

    # ORG patterns
    for pattern in _get_org_patterns():
        _record(list(pattern.finditer(clean)), "ORG")

    # LOC patterns
    for pattern in _get_loc_patterns():
        _record(list(pattern.finditer(clean)), "LOC")

    # Sort entities by start position to ensure stable ordering
    entities: List[Tuple[str, str, int, int]] = list(entities_dict.values())
    entities.sort(key=lambda x: x[2])
    return entities