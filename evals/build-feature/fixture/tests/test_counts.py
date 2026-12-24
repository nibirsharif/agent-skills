import unittest

from textstats.counts import word_count


class WordCount(unittest.TestCase):
    def test_counts_words(self):
        self.assertEqual(word_count("one two  three\nfour"), 4)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)
