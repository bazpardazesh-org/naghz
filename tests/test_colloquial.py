import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.colloquial import ColloquialConverter


class TestColloquial(unittest.TestCase):
    def test_conversion(self) -> None:
        conv = ColloquialConverter()
        text = "میخوام برم خونه"
        self.assertEqual(conv.convert(text), "می‌خواهم برم خانه")


if __name__ == "__main__":
    unittest.main()


def test_colloquial_conversion() -> None:
    conv = ColloquialConverter()
    text = "میخوام برم خونه"
    assert conv.convert(text) == "می‌خواهم برم خانه"