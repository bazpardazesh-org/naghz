"""Example demonstrating the Pipeline utility in naghz.

This script chains together multiple processing steps into a single
pipeline.  In this example we normalise the input text and then
tokenise it into words.  You can extend the list of steps with any
callable, including bound methods of the provided classes, to build
custom processing workflows.
"""

from naghz import Pipeline, Normalizer, Tokenizer, ColloquialConverter


def main() -> None:
    text = "سلام! میخوام برم خونه و بعد در تهران می‌بینمت."
    pipeline = Pipeline([
        Normalizer(),
        ColloquialConverter(),
        Tokenizer().tokenize_words,
    ])
    tokens = pipeline(text)
    print(f"Input : {text}")
    print("Tokens:", tokens)


if __name__ == "__main__":
    main()