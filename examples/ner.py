"""Example demonstrating named entity recognition (NER).

This script extracts PERSON, ORG and LOC entities from a sample Persian
sentence.  Duplicate spans are removed and entities are returned in the
order they appear in the text.
"""

from naghz import recognize_entities


def main() -> None:
    text = "علی در شرکت پارس و بانک ملی در تهران و اصفهان کار می‌کند."
    entities = recognize_entities(text)
    print(f"Text: {text}")
    print("Entities:")
    for span, typ, start, end in entities:
        print(f"  {span!r} ({typ}) at [{start}, {end})")


if __name__ == "__main__":
    main()