import unittest

from main import text_to_morse


class TextToMorseTests(unittest.TestCase):
    def test_converts_letters_and_separates_words(self) -> None:
        self.assertEqual(text_to_morse("SOS hello"), "... --- ... / .... . .-.. .-.. ---")

    def test_converts_digits_and_punctuation(self) -> None:
        self.assertEqual(text_to_morse("A1!"), ".- .---- -.-.--")

    def test_normalizes_whitespace(self) -> None:
        self.assertEqual(text_to_morse("  A \n B\tC  "), ".- / -... / -.-.")

    def test_omits_unsupported_characters(self) -> None:
        self.assertEqual(text_to_morse("A🙂B"), ".- -...")

    def test_returns_empty_string_for_empty_or_unsupported_input(self) -> None:
        self.assertEqual(text_to_morse(" \n\t "), "")
        self.assertEqual(text_to_morse("🙂"), "")


if __name__ == "__main__":
    unittest.main()
