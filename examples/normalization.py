"""Example demonstrating text normalization with naghz.

This script shows how to normalise a Persian string using the Normalizer
class. It removes diacritics, converts Arabic letters to their Persian
equivalents, standardises punctuation and digits, and collapses
extraneous whitespace.
"""

from naghz import Normalizer


def main() -> None:
    text = "عَلَی ۱۲۳۴، چطورى؟"
    normalizer = Normalizer()
    clean = normalizer(text)
    print(f"Input : {text}")
    print(f"Output: {clean}")


if __name__ == "__main__":
    main()