"""Part-of-speech tagging interfaces and pipeline steps.

This module defines a lightweight abstraction layer over different POS
tagging backends.  The :class:`Tagger` base class exposes a minimal API that
all implementations should follow.  The :class:`POSTaggerStep` makes it easy
to plug any :class:`Tagger` into the existing :class:`~naghz.pipeline.Pipeline`
implementation.

Only a handful of features are required: the tagger operates on a sequence of
pre-tokenised strings and returns a list of coarse ``UPOS`` tags in the same
order.  Concrete backends (e.g. based on Stanza, CRF or neural models) live in
other modules but conform to this interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, List, Sequence, Tuple


class Tagger(ABC):
    """Abstract base class for part‑of‑speech taggers.

    Subclasses must implement :meth:`tag` which accepts a sequence of tokens
    and returns a list of Universal POS (UPOS) tags.  The returned list must
    have the same length as the input.
    """

    @abstractmethod
    def tag(self, tokens: Sequence[str]) -> List[str]:
        """Tag a sequence of tokens with ``UPOS`` labels."""

    def __call__(self, tokens: Sequence[str]) -> List[str]:  # pragma: no cover - trivial
        return self.tag(tokens)


class POSTaggerStep:
    """Pipeline step that applies a :class:`Tagger` to input tokens.

    The step accepts either an iterable of tokens or a single string.  If a
    string is provided it will be treated as a single token.  The output is a
    list of ``(token, tag)`` pairs, making it convenient to inspect downstream
    results.
    """

    def __init__(self, tagger: Tagger) -> None:
        self.tagger = tagger

    def __call__(self, tokens: Iterable[str]) -> List[Tuple[str, str]]:
        token_list = list(tokens)
        tags = self.tagger.tag(token_list)
        return list(zip(token_list, tags))

