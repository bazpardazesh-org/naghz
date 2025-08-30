import os
import sys
import unittest

# Ensure the naghz package in src is discoverable when running tests without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from naghz.ner import recognize_entities


class TestNER(unittest.TestCase):
    def test_basic(self) -> None:
        text = "علی در شرکت پارس و بانک ملی در تهران کار می‌کند."
        ents = recognize_entities(text)
        types = [typ for _, typ, _, _ in ents]
        self.assertIn("PERSON", types)
        self.assertTrue(types.count("ORG") >= 1)
        self.assertIn("LOC", types)


if __name__ == "__main__":
    unittest.main()


def test_ner_basic() -> None:
    text = "علی در شرکت پارس و بانک ملی در تهران کار می‌کند."
    ents = recognize_entities(text)
    # Expected: علی as PERSON, شرکت as ORG, بانک as ORG, تهران as LOC
    types = [typ for _, typ, _, _ in ents]
    assert "PERSON" in types
    assert types.count("ORG") >= 1
    assert "LOC" in types