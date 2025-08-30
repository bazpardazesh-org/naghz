"""Tokenization utilities for Persian text.

The :class:`Tokenizer` class provides simple sentence and word tokenisation.
It uses regular expressions to split sentences at punctuation marks and to
identify words, URLs, email addresses and hashtags. The implementation is
purposefully light-weight and does not require external libraries.
"""

from __future__ import annotations

import re
from typing import List


class Tokenizer:
    """Simple sentence and word tokenizer for Persian text."""

    # Split sentences on periods, exclamation/question marks (both Arabic and Latin)
    _sentence_pattern = re.compile(r"([^.!؟?]+[.!؟?])", re.UNICODE)

    # Token pattern order: URL, email, hashtag, word (letters/digits/underscore/ZWNJ), any non‑whitespace
    #
    # The original implementation used ``\w+`` for word tokens.  However,
    # Persian orthography frequently employs the zero‑width non‑joiner (ZWNJ,
    # U+200C) to separate affixes (for example "می‌خواهم").  Python's ``\w``
    # character class does not treat the ZWNJ as part of a word, causing
    # such forms to be split into multiple tokens.  To improve downstream
    # tasks like sentiment analysis and colloquial conversion, we
    # explicitly include the ZWNJ in the word pattern.  The updated
    # pattern below matches sequences of word characters or ZWNJs as a
    # single token.  As before, URLs, email addresses and hashtags are
    # given precedence over generic word matching.
    _token_pattern = re.compile(
        r"(https?://\S+|\S+@\S+|#\w+|[\w\u200c]+|\S)",
        re.UNICODE,
    )

    def tokenize_sentences(self, text: str) -> List[str]:
        """Split text into sentences, preserving sentence-ending punctuation."""
        if not text:
            return []
        sentences: List[str] = []
        start = 0
        for match in self._sentence_pattern.finditer(text):
            sentences.append(match.group(0).strip())
            start = match.end()
        # Handle the remainder (if text does not end with punctuation)
        if start < len(text):
            remainder = text[start:].strip()
            if remainder:
                sentences.append(remainder)
        return sentences

    def tokenize_words(self, text: str) -> List[str]:
        """Split text into a list of tokens (words, punctuation, URLs, etc.)."""
        if not text:
            return []
        tokens: List[str] = []
        for match in self._token_pattern.finditer(text):
            token = match.group(0)
            # strip whitespace tokens
            if not token.strip():
                continue
            tokens.append(token)
        return tokens

    def __call__(self, text: str) -> List[str]:
        return self.tokenize_words(text)