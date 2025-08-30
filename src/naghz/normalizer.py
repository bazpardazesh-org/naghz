"""Normalization utilities for Persian text.

The :class:`Normalizer` class performs a set of common normalizations for
Persian texts such as converting Arabic characters to their Persian
equivalents, removing diacritics, standardising punctuation, converting
Persian digits to Latin digits and fixing spacing issues. You can call an
instance directly to normalise a text string.
"""

from __future__ import annotations

import re
from typing import Iterable


class Normalizer:
    """Normalize Persian text.

    The normaliser can perform several transforms:

    * Convert Arabic letters (ي/ك) to Persian equivalents (ی/ک).
    * Remove Arabic diacritics (اِعراب) such as فَتَحه، ضمّه، کسره، تنوین، تشدید.
    * Standardise punctuation to ASCII equivalents.
    * Convert Persian and Arabic digits to Latin digits.
    * Collapse multiple spaces into one and strip leading/trailing whitespace.
    """

    # Mapping of Arabic characters to Persian characters
    _arabic_to_persian = str.maketrans({
        "ي": "ی",
        "ك": "ک",
    })

    # Mapping of Persian digits to Latin digits
    _digit_map = str.maketrans({
        "۰": "0",
        "۱": "1",
        "۲": "2",
        "۳": "3",
        "۴": "4",
        "۵": "5",
        "۶": "6",
        "۷": "7",
        "۸": "8",
        "۹": "9",
        # Also convert Arabic-Indic digits
        "٠": "0",
        "١": "1",
        "٢": "2",
        "٣": "3",
        "٤": "4",
        "٥": "5",
        "٦": "6",
        "٧": "7",
        "٨": "8",
        "٩": "9",
    })

    # Pattern to remove combining marks (Arabic diacritics)
    _diacritics_pattern = re.compile(
        "[\u064B-\u065F\u0670\u0674]"
    )  # Covers Fathatan, Dammatan, Kasratan, Fatha, Damma, Kasra, Shadda, Sukun, small Alef, Hamza above etc.

    # Map various punctuation to ASCII; Persian comma/semicolon/question mark to Latin
    _punct_map = str.maketrans({
        "،": ",",
        "؛": ";",
        "؟": "?",
        "«": '"',
        "»": '"',
    })

    _whitespace_pattern = re.compile(r"\s+")

    def __init__(self, extra_chars: Iterable[str] | None = None) -> None:
        """Create a normalizer.

        Parameters
        ----------
        extra_chars : Iterable[str], optional
            Additional characters to remove from the text during normalisation.
        """
        self.extra_chars = set(extra_chars or [])

    def _remove_diacritics(self, text: str) -> str:
        """Remove Arabic diacritics from text."""
        return self._diacritics_pattern.sub("", text)

    def _standardise_characters(self, text: str) -> str:
        """Convert Arabic characters to Persian equivalents and digits to Latin."""
        # Convert basic Arabic forms to Persian forms
        text = text.translate(self._arabic_to_persian)
        # Convert digits
        text = text.translate(self._digit_map)
        # Translate punctuation
        text = text.translate(self._punct_map)
        return text

    def _remove_extra_chars(self, text: str) -> str:
        for ch in self.extra_chars:
            text = text.replace(ch, "")
        return text

    def _fix_spacing(self, text: str) -> str:
        """Collapse multiple spaces and strip leading/trailing whitespace."""
        text = self._whitespace_pattern.sub(" ", text)
        return text.strip()

    def normalize(self, text: str) -> str:
        """Normalize the input text and return a cleaned string."""
        if not isinstance(text, str):
            raise TypeError("Normalizer expects a string input")
        # Remove diacritics
        cleaned = self._remove_diacritics(text)
        # Standardise characters and digits
        cleaned = self._standardise_characters(cleaned)
        # Remove any user-specified extra characters
        cleaned = self._remove_extra_chars(cleaned)
        # Collapse whitespace
        cleaned = self._fix_spacing(cleaned)
        return cleaned

    def __call__(self, text: str) -> str:
        return self.normalize(text)