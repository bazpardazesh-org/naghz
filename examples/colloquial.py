"""Example demonstrating colloquial to formal conversion.

This script shows how to convert common colloquial Persian forms into their
formal equivalents using the ColloquialConverter.  The mapping is
defined in ``data/colloquial_map.json`` and can be extended by users.
"""

from naghz import ColloquialConverter


def main() -> None:
    text = "میخوام برم خونه و بعد میام پیشت"
    conv = ColloquialConverter()
    formal = conv(text)
    print(f"Original: {text}")
    print(f"Formal  : {formal}")


if __name__ == "__main__":
    main()