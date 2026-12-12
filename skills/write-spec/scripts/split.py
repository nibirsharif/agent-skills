#!/usr/bin/env python3
"""Say whether an input document is too large for one spec, and check a split of it into features.

Usage: python3 split.py DOCUMENT              count the document's labelled statements
       python3 split.py DOCUMENT SPLIT        check a split (use - to read it from standard input)
       python3 split.py DOCUMENT SPLIT FEATURE   print the document as one feature reads it

DOCUMENT is the input the requirements are written from. Its labelled statements are counted as trace.py
counts them: a table row, a list item, a heading, or a line that starts with a label such as `PL-07`.

With DOCUMENT alone, prints one line and exits 0:

  one <n>         <n> labelled statements, at most LIMIT: write one spec
  split <n>       more than LIMIT: propose a split, as splitting.md says
  unlabelled      the document labels no statements: count them yourself against LIMIT

SPLIT is a split proposal or a saved `features.md`. A feature's line is ``- `<feature>`: <its rows>. <what it
delivers>.``, and one line, `In no feature: <rows>.`, holds the rows that belong to none. A range gives every
label in it when both ends are written in full: `PL-02 to PL-07`. Prints one line for each fault, then a count:

  UNASSIGNED <label>    a labelled statement that no feature takes and `In no feature:` does not list
  TWICE <label>         a label in two features, or in a feature and in `In no feature:`
  UNKNOWN <label>       a label the document does not hold
  NAME <feature>        a feature named on two lines

With FEATURE, a name SPLIT lists, prints DOCUMENT without the labelled statements that SPLIT gives to another
feature or to none: its prose, its headings, and the feature's own statements stay, in the document's order.
A line `[<n> statements of other features left out]` stands where a run of them was. Exits 1 when SPLIT does
not list FEATURE.

Exits 1 when it printed a fault and 2 on a usage error. Python 3 standard library only.
"""

import importlib.util
import sys
from pathlib import Path

LIMIT = 20  # the most statements one spec takes, measured: evals/write-spec/benchmark/baseline-sizes.md

spec = importlib.util.spec_from_file_location("write_spec_trace", Path(__file__).resolve().parent / "trace.py")
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)


def size(document):
    """The line to print for a document alone."""
    count = len(trace.statements(document))
    if not count:
        return "unlabelled"
    return f"{'split' if count > LIMIT else 'one'} {count}"


def spellings(text):
    """{key: the label as the text writes it}, for a label the document does not hold."""
    return {trace.key(m.group(1), m.group(2)): m.group(0) for m in trace.NAMED.finditer(text)}


def check(document, split):
    """(the fault lines, the number of labelled statements, of features, and of statements in no feature)."""
    labelled = trace.statements(document)
    takes, none, twice_named = {}, set(), []
    for line in split.splitlines():
        m = trace.FEATURE.match(line)
        if m:
            if m.group(1) in takes:
                twice_named.append(m.group(1))
            takes.setdefault(m.group(1), set()).update(trace.named(trace.rows_of(m.group(2))))
        m = trace.NO_FEATURE.match(line)
        if m:
            none |= trace.named(m.group(1))
    faults = [f"NAME {name}: named on two lines" for name in twice_named]
    homes = {}
    for name, keys in [*takes.items(), ("In no feature", none)]:
        for key in keys:
            homes.setdefault(key, []).append(name)
    for key, (label, start) in labelled.items():
        if key not in homes:
            faults.append(f"UNASSIGNED {label}: {start[:90]}")
        elif len(homes[key]) > 1:
            faults.append(f"TWICE {label}: {', '.join(homes[key])}")
    written = spellings(split)
    faults += [f"UNKNOWN {written.get(key, key[0] + str(key[1][0]))}: {', '.join(names)}"
               for key, names in homes.items() if key not in labelled]
    return faults, len(labelled), len(takes), len(none & set(labelled))


def view(document, split, feature):
    """The document's text as one feature reads it, or None when the split does not list the feature."""
    takes, none = trace.features(split)
    if feature not in takes:
        return None
    others = (set().union(*takes.values()) | none) - takes[feature]
    labelled = trace.statements(document)
    out, left = [], 0
    for line in document.splitlines():
        m = trace.STATEMENT.match(line)
        k = trace.key(m.group(1), m.group(2)) if m and trace.is_label(m.group(1)) else None
        if k in labelled and k in others:
            left += 1
            continue
        if left:
            out.append(f"[{left} statement{'s' if left > 1 else ''} of other features left out]")
            left = 0
        out.append(line)
    if left:
        out.append(f"[{left} statement{'s' if left > 1 else ''} of other features left out]")
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) == 3:
        text = view(Path(argv[0]).read_text(), Path(argv[1]).read_text(), argv[2])
        if text is None:
            print(f"`{argv[2]}` is not a feature of {argv[1]}", file=sys.stderr)
            return 1
        sys.stdout.write(text)
        return 0
    if len(argv) not in (1, 2):
        print(__doc__.split("\n\n")[1].strip(), file=sys.stderr)
        return 2
    document = Path(argv[0]).read_text()
    if len(argv) == 1:
        print(size(document))
        return 0
    split = sys.stdin.read() if argv[1] == "-" else Path(argv[1]).read_text()
    faults, total, count, none = check(document, split)
    for fault in faults:
        print(fault)
    print(f"{total} labelled statements, {count} features, {none} in no feature, {len(faults)} to fix")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
