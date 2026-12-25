"""Word counts and reading time."""


def word_count(text):
    """The number of whitespace-separated words in text."""
    return len(text.split())


def reading_minutes(text, speed=200):
    """The whole minutes needed to read text at speed words per minute."""
    return round(word_count(text) / speed)
