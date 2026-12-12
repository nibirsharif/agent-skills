"""Sentence counts."""

import re


def sentence_count(text):
    """The number of sentences in text: runs of characters that end in a full stop, a question mark, or an exclamation mark."""
    return len(re.findall(r"[^.!?]+[.!?]", text))
