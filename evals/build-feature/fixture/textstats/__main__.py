"""The command: python3 -m textstats words FILE."""

import sys

from textstats.counts import word_count


def main(argv):
    if len(argv) != 2 or argv[0] != "words":
        print("usage: python3 -m textstats words FILE", file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        print(word_count(f.read()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
