"""Example demonstrating tokenisation with naghz.

This script tokenises a Persian sentence into words and sentences using
the Tokenizer class.  The updated tokenizer correctly handles words
containing the zero‑width non‑joiner (ZWNJ) as a single token.
"""

from naghz import Tokenizer


def main() -> None:
    text = "سلام دنیا! من می‌خواهم #تست انجام بدم. آیا آماده‌ای؟"
    tokenizer = Tokenizer()
    words = tokenizer.tokenize_words(text)
    sentences = tokenizer.tokenize_sentences(text)
    print(f"Input sentence: {text}")
    print("Word tokens    :", words)
    print("Sentence tokens:", sentences)


if __name__ == "__main__":
    main()