"""Wrappers around the `stanza` library."""

from __future__ import annotations

from typing import Sequence, List

from ..parsing import Dependency
from ..tagging import Tagger
from ..parsing import DependencyParser


class StanzaTagger(Tagger):
    """POS tagger using the pretrained Stanza models.

    The class lazily initialises the Stanza pipeline, keeping the core library
    free of heavy imports when the tagger is not used.  It expects
    pre-tokenised input and returns a list of UPOS tags.
    """

    def __init__(self, lang: str = "fa", use_gpu: bool = False) -> None:
        try:
            import stanza
        except ImportError as exc:  # pragma: no cover - exercised in tests
            raise RuntimeError("stanza is not installed") from exc

        self._nlp = stanza.Pipeline(
            lang=lang,
            processors="tokenize,pos",
            tokenize_pretokenized=True,
            use_gpu=use_gpu,
        )

    def tag(self, tokens: Sequence[str]) -> List[str]:
        doc = self._nlp([tokens])
        return [w.upos or "X" for w in doc.sentences[0].words]


class StanzaDependencyParser(DependencyParser):
    """Dependency parser backed by Stanza."""

    def __init__(self, lang: str = "fa", use_gpu: bool = False) -> None:
        try:
            import stanza
        except ImportError as exc:  # pragma: no cover - exercised in tests
            raise RuntimeError("stanza is not installed") from exc

        self._nlp = stanza.Pipeline(
            lang=lang,
            processors="tokenize,pos,depparse",
            tokenize_pretokenized=True,
            use_gpu=use_gpu,
        )

    def parse(self, tokens: Sequence[str]) -> List[Dependency]:
        doc = self._nlp([tokens])
        words = doc.sentences[0].words
        return [
            Dependency(
                id=w.id,
                text=w.text,
                upos=w.upos or "X",
                head=w.head,
                deprel=w.deprel or "dep",
            )
            for w in words
        ]

