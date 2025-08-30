"""Dependency parsing interfaces and utilities."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Iterable, List, Sequence


@dataclass
class Dependency:
    """A single token annotated with dependency information."""

    id: int
    text: str
    upos: str
    head: int
    deprel: str


class DependencyParser(ABC):
    """Abstract base class for dependency parsers."""

    @abstractmethod
    def parse(self, tokens: Sequence[str]) -> List[Dependency]:
        """Parse a sequence of tokens into dependency relations."""

    def __call__(self, tokens: Sequence[str]) -> List[Dependency]:  # pragma: no cover - trivial
        return self.parse(tokens)


class DependencyParserStep:
    """Pipeline step that applies a :class:`DependencyParser`."""

    def __init__(self, parser: DependencyParser) -> None:
        self.parser = parser

    def __call__(self, tokens: Iterable[str]) -> List[Dependency]:
        token_list = list(tokens)
        return self.parser.parse(token_list)

