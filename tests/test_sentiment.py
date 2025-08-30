import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.sentiment import analyze_sentiment


class TestSentiment(unittest.TestCase):
    def test_positive(self) -> None:
        text = "این فیلم عالی بود و بازیگران خوب بودند"
        result = analyze_sentiment(text)
        self.assertEqual(result["label"], "positive")

    def test_negative(self) -> None:
        text = "این تجربه بد و افتضاح بود"
        result = analyze_sentiment(text)
        self.assertEqual(result["label"], "negative")


if __name__ == "__main__":
    unittest.main()


def test_sentiment_positive() -> None:
    text = "این فیلم عالی بود و بازیگران خوب بودند"
    result = analyze_sentiment(text)
    assert result["label"] == "positive"


def test_sentiment_negative() -> None:
    text = "این تجربه بد و افتضاح بود"
    result = analyze_sentiment(text)
    assert result["label"] == "negative"