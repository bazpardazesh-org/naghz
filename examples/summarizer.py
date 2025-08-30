"""Example demonstrating extractive summarisation with naghz.

This script summarises a Persian paragraph by selecting the top few
sentences using a TextRank-inspired algorithm.  The number of output
sentences can be adjusted via the ``sentences`` parameter.
"""

from naghz import summarize


def main() -> None:
    text = (
        "تهران پایتخت ایران است. جمعیت این شهر بسیار زیاد و پر تراکم است. "
        "بسیاری از دانشگاه‌های مهم کشور در تهران قرار دارند. "
        "بناهای تاریخی متعددی نیز در این شهر دیده می‌شود. "
        "آلودگی هوا یکی از مشکلات اصلی تهران است. "
        "این شهر مراکز فرهنگی و اقتصادی بسیاری دارد."
    )
    summary = summarize(text, sentences=2)
    print("Original text:\n", text)
    print("\nSummary:")
    for sent in summary:
        print(f"- {sent}")


if __name__ == "__main__":
    main()