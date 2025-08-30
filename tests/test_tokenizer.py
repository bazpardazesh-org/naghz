import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.tokenizer import Tokenizer


class TestTokenizer(unittest.TestCase):
    def test_tokenize_words_basic(self) -> None:
        tokenizer = Tokenizer()
        tokens = tokenizer.tokenize_words("سلام دنیا!")
        self.assertEqual(tokens, ["سلام", "دنیا", "!"])

    def test_tokenize_sentences_basic(self) -> None:
        tokenizer = Tokenizer()
        sents = tokenizer.tokenize_sentences("سلام دنیا. خوبی؟")
        self.assertEqual(sents, ["سلام دنیا.", "خوبی؟"])


if __name__ == "__main__":
    unittest.main()


def test_tokenize_words_basic() -> None:
    tokenizer = Tokenizer()
    tokens = tokenizer.tokenize_words("سلام دنیا!")
    assert tokens == ["سلام", "دنیا", "!"]


def test_tokenize_sentences_basic() -> None:
    tokenizer = Tokenizer()
    sents = tokenizer.tokenize_sentences("سلام دنیا. خوبی؟")
    assert sents == ["سلام دنیا.", "خوبی؟"]