import unittest

from wordcount import count_words


class TestCountWords(unittest.TestCase):
    def test_basic_sentence(self):
        self.assertEqual(count_words("hello world"), 2)

    def test_single_word(self):
        self.assertEqual(count_words("hello"), 1)

    def test_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)


if __name__ == "__main__":
    unittest.main()
