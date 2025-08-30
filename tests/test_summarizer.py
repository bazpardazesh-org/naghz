import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.summarizer import summarize


class TestSummarizer(unittest.TestCase):
    def test_basic(self) -> None:
        text = (
            "تهران پایتخت ایران است. جمعیت این شهر بسیار زیاد و پر تراکم است. "
            "بسیاری از دانشگاه‌های مهم کشور در تهران قرار دارند. "
            "بناهای تاریخی متعددی نیز در این شهر دیده می‌شود. "
            "آلودگی هوا یکی از مشکلات اصلی تهران است. "
        )
        summary = summarize(text, sentences=2)
        self.assertEqual(len(summary), 2)
        for sent in summary:
            self.assertIn(sent, text)


if __name__ == "__main__":
    unittest.main()


def test_summarizer_basic() -> None:
    text = (
        "تهران پایتخت ایران است. جمعیت این شهر بسیار زیاد و پر تراکم است. "
        "بسیاری از دانشگاه‌های مهم کشور در تهران قرار دارند. "
        "بناهای تاریخی متعددی نیز در این شهر دیده می‌شود. "
        "آلودگی هوا یکی از مشکلات اصلی تهران است. "
    )
    summary = summarize(text, sentences=2)
    # Ensure that two sentences are returned and they are part of the original text
    assert len(summary) == 2
    for sent in summary:
        assert sent in text