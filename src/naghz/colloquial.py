"""Convert colloquial Persian forms to their formal equivalents.

The :class:`ColloquialConverter` loads a mapping from colloquial words and
phrases to formal forms and applies those replacements on tokenised text. The
mapping is stored in ``data/colloquial_map.json`` and can be extended by
contributors. The converter operates at the token level to avoid accidental
replacement of substrings inside larger words.
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from typing import Dict, Iterable, List
import re  # imported for punctuation matching

from .tokenizer import Tokenizer

_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


@lru_cache(maxsize=1)
def _load_map() -> Dict[str, str]:
    path = os.path.join(_DATA_DIR, "colloquial_map.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


class ColloquialConverter:
    """Replace colloquial tokens in text with formal equivalents."""

    def __init__(self, mapping: Dict[str, str] | None = None) -> None:
        # Use provided mapping or load from disk
        self.mapping: Dict[str, str] = mapping or _load_map()
        self.tokenizer = Tokenizer()

    def convert(self, text: str) -> str:
        """Convert colloquial forms in the given text to their formal variants.

        The method tokenises the text, replaces each token if it exists in the
        mapping, and then joins the tokens back with spaces. Punctuation tokens
        are attached directly after the previous token without additional
        spacing.
        """
        tokens = self.tokenizer.tokenize_words(text)
        out: List[str] = []
        for tok in tokens:
            repl = self.mapping.get(tok, tok)
            out.append(repl)
        # Join tokens, attaching punctuation to previous token without space
        joined: List[str] = []
        for tok in out:
            if not joined:
                joined.append(tok)
                continue
            # If token is a punctuation mark, attach it to the previous token
            if re.match(r"^[\.,!?;:؟؛]$", tok):
                joined[-1] += tok
            else:
                joined.append(tok)
        return " ".join(joined)

    def __call__(self, text: str) -> str:
        return self.convert(text)