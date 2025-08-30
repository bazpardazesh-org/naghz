"""Example demonstrating sentiment analysis with naghz.

This script runs the lexicon‑based sentiment analyser on a handful of
Persian sentences and prints the resulting label and numeric score.  The
analyser supports negation and intensifiers and attempts to handle
different morphological variants of words via lemma and stem lookups.
"""

from naghz import analyze_sentiment


def main() -> None:
    texts = [
        "این فیلم عالی بود و بازیگران خوب بودند.",
        "این تجربه بد و افتضاح بود.",
        "این دستگاه از نظر کیفیت عالیه اما قیمتش بدترین است.",
        "خدمات خیلی خوب بود ولی سرعتش بهتر می‌توانست باشد.",
    ]
    for t in texts:
        result = analyze_sentiment(t)
        print(f"{t}\n  → {result}\n")


if __name__ == "__main__":
    main()