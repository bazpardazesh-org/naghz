import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.pipeline import Pipeline
from naghz.normalizer import Normalizer
from naghz.tokenizer import Tokenizer


class TestPipeline(unittest.TestCase):
    def test_pipeline_normalize_then_tokenize(self) -> None:
        text = "سلام!"
        pipeline = Pipeline(steps=[Normalizer(), Tokenizer().tokenize_words])
        result = pipeline.run(text)
        self.assertEqual(result, ["سلام", "!"])

    def test_add_step(self) -> None:
        text = "سلام دنیا"
        pipeline = Pipeline(steps=[Normalizer()])
        pipeline.add_step(Tokenizer().tokenize_words)
        result = pipeline.run(text)
        self.assertEqual(result, ["سلام", "دنیا"])


if __name__ == "__main__":
    unittest.main()


def test_pipeline_normalize_then_tokenize() -> None:
    text = "سلام!"
    pipeline = Pipeline(steps=[Normalizer(), Tokenizer().tokenize_words])
    result = pipeline.run(text)
    assert result == ["سلام", "!"]


def test_pipeline_add_step() -> None:
    text = "سلام دنیا"
    pipeline = Pipeline(steps=[Normalizer()])
    pipeline.add_step(Tokenizer().tokenize_words)
    result = pipeline.run(text)
    assert result == ["سلام", "دنیا"]

