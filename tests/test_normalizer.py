import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.normalizer import Normalizer


class TestNormalizer(unittest.TestCase):
    def test_removes_diacritics_and_converts_digits(self) -> None:
        norm = Normalizer()
        text = "عَلَی ۱۲۳"
        self.assertEqual(norm.normalize(text), "علی 123")

    def test_standardises_characters(self) -> None:
        norm = Normalizer()
        text = "علي و علي"
        self.assertEqual(norm.normalize(text), "علی و علی")


if __name__ == "__main__":
    unittest.main()


def test_normalizer_removes_diacritics_and_converts_digits() -> None:
    norm = Normalizer()
    # string with diacritics and arabic digits
    text = "عَلَی ۱۲۳"
    assert norm.normalize(text) == "علی 123"


def test_normalizer_standardises_characters() -> None:
    norm = Normalizer()
    text = "علي و علي"
    # Arabic letter 'ي' should be converted to Persian 'ی'
    assert norm.normalize(text) == "علی و علی"