"""The command: python3 -m textstats words FILE, or time [--speed N] FILE."""

import re
import sys

from textstats.counts import reading_minutes, word_count

USAGE = "usage: python3 -m textstats words FILE | time [--speed N] FILE"


def fail(message, code):
    print(message, file=sys.stderr)
    return code


def time(args):
    speed = "200"
    if "--speed" in args[:-1]:
        at = args.index("--speed")
        speed, args = args[at + 1], args[:at] + args[at + 2:]
    if not re.fullmatch(r"[0-9]+", speed) or int(speed) < 1:
        return fail("textstats: speed must be a whole number of 1 or more", 2)
    if len(args) != 1:
        return fail(USAGE, 2)
    try:
        with open(args[0], encoding="utf-8") as f:
            print(reading_minutes(f.read(), int(speed)))
    except (FileNotFoundError, NotADirectoryError):
        return fail(f"textstats: no such file: {args[0]}", 1)
    return 0


def main(argv):
    if argv[:1] == ["time"]:
        return time(argv[1:])
    if len(argv) != 2 or argv[0] != "words":
        return fail(USAGE, 2)
    with open(argv[1], encoding="utf-8") as f:
        print(word_count(f.read()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
