#!/usr/bin/env python3
"""List the labelled statements of an input document that a requirements file never names.

Usage: python3 trace.py INPUT REQUIREMENTS

INPUT is the document the requirements were written from. A labelled statement is a table row, a list
item, a heading, or a line that starts with a label: letters, then a number, as in `PL-07`, `FR-A3`,
`REQ_12`, `US3`, or `FR-2.1`. One letter with a number and no hyphen (`D1`, `Q3`) is not a label, and
neither is a kind of label that fewer than 3 statements carry. REQUIREMENTS is the saved file. It names
a label when it holds it anywhere: in a `<!-- Source: ... -->` comment, or in a line that says why the
statement has no requirement. A range names every label in it when both ends are written in full:
`PL-02 to PL-07`. A label that looks like the file's own IDs (`FR-7`) is named only by a Source comment.

When the input was split into features, a `features.md` lies beside the feature's folder: one line a feature,
``- `<feature>`: <its rows>. <what it delivers>.``, as splitting.md gives it. Only the rows that file gives to
the feature whose folder holds REQUIREMENTS are then checked, since the others belong to other files.

Prints one `MISSING` line for each label the file never names, with the start of its statement, then a
count. Exits 1 when a label is missing and 2 on a usage error. An input with no labelled statements
prints `No labelled statements.` and exits 0. Python 3 standard library only.
"""

import re
import sys
from pathlib import Path

# Letters, then a number: `PL-07`, `FR-A3`, `REQ_12`, `US3`, `FR-2.1`. Group 1 is the stem, group 2 the number.
LABEL = r"([A-Za-z]{1,10}(?:[-_][A-Za-z]{1,10})*[-_]?)(\d+(?:\.\d+)*)"
# A label at the start of a table row, a list item, a heading, or a line, with what follows it on the line.
STATEMENT = re.compile(r"^\s*(?:\||[-*+]|#{1,6}|\d+[.)])?\s*(?:\*\*|__|`)?\[?" + LABEL
                       + r"\]?(?:\*\*|__|`)?\s*(?:[|:.)]|\s[-–—]\s)\s*(.*)$")
NAMED = re.compile(r"(?<![A-Za-z0-9])" + LABEL + r"(?![A-Za-z0-9])")
RANGE = re.compile(NAMED.pattern + r"\s*(?:to|through|–|—|-|\.\.+)\s*" + NAMED.pattern)
SOURCE = re.compile(r"<!--\s*Source:(.*?)-->", re.S)
# What a Source comment says of the file's own IDs, which is not the input's label of the same spelling.
OWN_ID = re.compile(r"\b(?:coverage gap in|answers? to|moved to)\s+(?:(?:FR|NFR|Q)-\d+(?:,? and |, )?)+", re.I)
# `foundation/NFR-002`: a requirement in another feature's file, which is never a label of the input
OTHER_ID = re.compile(r"\b[a-z0-9]+(?:-[a-z0-9]+)*/(?:FR|NFR|Q)-\d+\b")
OWN_STEMS = {"FR", "NFR", "Q"}
MIN_STATEMENTS = 3
INDEX = "features.md"
# A feature's line in features.md or in a split proposal: its name, its rows up to the first full stop, the rest.
FEATURE = re.compile(r"^\s*[-*]\s+`([a-z0-9]+(?:-[a-z0-9]+)*)`:\s*(.*)$")
NO_FEATURE = re.compile(r"^\s*In no feature:\s*(.*)$")


def key(stem, number):
    """One spelling of a label: `PL-07`, `pl_7`, and `PL7` are the same statement."""
    return re.sub(r"[-_]", "", stem).upper(), tuple(int(part) for part in number.rstrip(".").split("."))


def is_label(stem):
    return len(stem.rstrip("-_")) > 1


def statements(text):
    """The input's labelled statements in order: {key: (label as written, start of the statement)}."""
    found, per_kind = {}, {}
    for line in text.splitlines():
        m = STATEMENT.match(line)
        if not m or not is_label(m.group(1)):
            continue
        k = key(m.group(1), m.group(2))
        if k not in found:
            found[k] = (m.group(1) + m.group(2), m.group(3).split(" | ")[0].strip(" |*"))
            kind = re.match(r"[A-Za-z]+", m.group(1)).group(0).upper()
            per_kind[kind] = per_kind.get(kind, 0) + 1
    return {k: v for k, v in found.items()
            if per_kind[re.match(r"[A-Za-z]+", v[0]).group(0).upper()] >= MIN_STATEMENTS}


def named(text):
    """The keys of the labels a text names, with every label of a range of whole numbers."""
    found = {key(m.group(1), m.group(2)) for m in NAMED.finditer(text)}
    for m in RANGE.finditer(text):
        first, last = key(m.group(1), m.group(2)), key(m.group(3), m.group(4))
        if first[0] == last[0] and len(first[1]) == len(last[1]) == 1 and first[1] < last[1]:
            found.update((first[0], (n,)) for n in range(first[1][0], last[1][0] + 1))
    return found


def rows_of(rest):
    """The rows part of a feature's line: up to the first full stop that ends a sentence."""
    return re.split(r"\.(?:\s|$)", rest, maxsplit=1)[0]


def features(text):
    """({feature: the keys of the labels its line gives it}, the keys of the `In no feature:` line), in order."""
    found, none = {}, set()
    for line in text.splitlines():
        m = FEATURE.match(line)
        if m:
            found.setdefault(m.group(1), set()).update(named(rows_of(m.group(2))))
        m = NO_FEATURE.match(line)
        if m:
            none |= named(m.group(1))
    return found, none


def own_rows(requirements_path):
    """The keys features.md gives to the feature whose folder holds the file, or None when it gives it none."""
    folder = Path(requirements_path).resolve().parent
    index = folder.parent / INDEX
    try:
        found, _ = features(index.read_text())
    except OSError:
        return None
    return found.get(folder.name)


def missing(input_text, file_text, only=None):
    """(the number of labelled statements, [(label, start of statement)] for those the file never names).
    With only, a set of keys, the statements are those whose key is in it."""
    labelled = statements(input_text)
    if only is not None:
        labelled = {k: v for k, v in labelled.items() if k in only}
    file_text = OTHER_ID.sub(" ", file_text)
    anywhere = named(file_text)
    in_sources = named(" ".join(OWN_ID.sub(" ", source) for source in SOURCE.findall(file_text)))
    lost = [value for k, value in labelled.items() if k not in (in_sources if k[0] in OWN_STEMS else anywhere)]
    return len(labelled), lost


def main(argv):
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1].strip(), file=sys.stderr)
        return 2
    only = own_rows(argv[1])
    total, lost = missing(Path(argv[0]).read_text(), Path(argv[1]).read_text(), only)
    if not total:
        print("No labelled statements.")
        return 0
    for label, start in lost:
        print(f"MISSING {label}: {start[:90]}")
    whose = f" of `{Path(argv[1]).resolve().parent.name}`" if only is not None else ""
    print(f"{total} labelled statements{whose}, {len(lost)} named nowhere in {argv[1]}")
    return 1 if lost else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
