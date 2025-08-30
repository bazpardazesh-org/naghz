import os
import sys
import pytest

# Ensure package import
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from naghz.models.registry import resolve_pos, resolve_dep
from naghz.parsing.ud import to_conllu


def test_stanza_pos() -> None:
    pytest.importorskip('stanza')
    tagger = resolve_pos('stanza')
    tokens = ['سلام', 'دنیا']
    tags = tagger.tag(tokens)
    assert len(tags) == len(tokens)


def test_stanza_dep() -> None:
    pytest.importorskip('stanza')
    parser = resolve_dep('stanza')
    tokens = ['من', 'رفتم']
    deps = parser.parse(tokens)
    assert len(deps) == len(tokens)
    conllu = to_conllu(deps)
    assert '1\t' in conllu
