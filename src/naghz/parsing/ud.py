"""Utilities for working with the CoNLL‑U dependency format."""

from __future__ import annotations

from typing import Iterable, List

from . import Dependency

FIELDS = ["id", "form", "lemma", "upos", "xpos", "feats", "head", "deprel", "deps", "misc"]


def to_conllu(tokens: Iterable[Dependency]) -> str:
    """Serialise a list of :class:`Dependency` objects to CoNLL‑U."""

    lines: List[str] = []
    for tok in tokens:
        fields = [
            str(tok.id),
            tok.text,
            "_",
            tok.upos,
            "_",
            "_",
            str(tok.head),
            tok.deprel,
            "_",
            "_",
        ]
        lines.append("\t".join(fields))
    return "\n".join(lines)


def from_conllu(data: str) -> List[Dependency]:
    """Parse a CoNLL‑U string into :class:`Dependency` objects."""

    tokens: List[Dependency] = []
    for line in data.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 10:
            raise ValueError("Invalid CoNLL-U line: %s" % line)
        tokens.append(
            Dependency(
                id=int(parts[0]),
                text=parts[1],
                upos=parts[3],
                head=int(parts[6]),
                deprel=parts[7],
            )
        )
    return tokens


def pos_to_conllu(tokens: List[str], tags: List[str]) -> str:
    """Create a minimal CoNLL‑U document from tokens and POS tags."""

    deps = [
        Dependency(id=i + 1, text=tok, upos=tag, head=0, deprel="root")
        for i, (tok, tag) in enumerate(zip(tokens, tags))
    ]
    return to_conllu(deps)

