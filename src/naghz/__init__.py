"""naghz: A lightweight Persian NLP toolkit."""

from .pipeline import Pipeline  # noqa: F401
from .normalizer import Normalizer  # noqa: F401
from .tokenizer import Tokenizer  # noqa: F401
from .colloquial import ColloquialConverter  # noqa: F401
from .sentiment import analyze_sentiment  # noqa: F401
from .ner import recognize_entities  # noqa: F401
from .summarizer import summarize  # noqa: F401
from .tagging import Tagger, POSTaggerStep  # noqa: F401
from .parsing import DependencyParser, DependencyParserStep  # noqa: F401

__all__ = [
    "Pipeline",
    "Normalizer",
    "Tokenizer",
    "ColloquialConverter",
    "analyze_sentiment",
    "recognize_entities",
    "summarize",
    "Tagger",
    "POSTaggerStep",
    "DependencyParser",
    "DependencyParserStep",
]

__version__ = "1.0.0"
