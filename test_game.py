import unittest

from game import WortDuell
from words import WORDS


class TestWortDuell(unittest.TestCase):

    def test_question_has_three_different_options(self):
        game = WortDuell()
        for word in WORDS:
            _, german, options = game._create_question(word)
            self.assertEqual(len(options), 3)
            self.assertEqual(len(set(options)), 3)
            self.assertIn(german, options)

    def test_too_few_words_raises_error(self):
        with self.assertRaises(ValueError):
            WortDuell(WORDS[:2])


if __name__ == "__main__":
    unittest.main()