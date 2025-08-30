"""Model registry for resolving tagging and parsing backends."""

from __future__ import annotations

from typing import Callable, Dict, TypeVar

from ..tagging import Tagger
from ..parsing import DependencyParser

T = TypeVar("T")


class _Registry(Dict[str, Callable[..., T]]):
    def resolve(self, name: str, **kwargs) -> T:
        try:
            factory = self[name]
        except KeyError as exc:  # pragma: no cover - simple error path
            raise ValueError(f"Unknown model: {name}") from exc
        return factory(**kwargs)


_POS_REGISTRY: _Registry[Tagger] = _Registry()
_DEP_REGISTRY: _Registry[DependencyParser] = _Registry()


def register_pos(name: str, factory: Callable[..., Tagger]) -> None:
    _POS_REGISTRY[name] = factory


def register_dep(name: str, factory: Callable[..., DependencyParser]) -> None:
    _DEP_REGISTRY[name] = factory


def resolve_pos(name: str, **kwargs) -> Tagger:
    return _POS_REGISTRY.resolve(name, **kwargs)


def resolve_dep(name: str, **kwargs) -> DependencyParser:
    return _DEP_REGISTRY.resolve(name, **kwargs)


# Register built-in backends lazily to avoid importing heavy dependencies when
# the registry itself is imported.
try:  # pragma: no cover - registration code exercised indirectly
    from ..integrations.stanza import StanzaDependencyParser, StanzaTagger

    register_pos("stanza", StanzaTagger)
    register_dep("stanza", StanzaDependencyParser)
except Exception:  # ImportError or stanza missing
    pass

