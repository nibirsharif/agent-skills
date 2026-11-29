#!/usr/bin/env python3
"""Count the labelled statements of an input that a saved requirements file leaves out.

Usage: python3 evals/write-spec/benchmark/lost.py <label> [<label> ...]
       python3 evals/write-spec/benchmark/lost.py --file <requirements.md> <reference.md> [<reply.md>]

With labels, reads what bench.py saved in evals/write-spec/runs/bench-<label>/ for each input whose
reference.md has a `Labels:` line: the requirements file the run wrote, kept under <input>.files/ (or
<input>-r1.files/, ... from a run with --runs), and the reply beside it. With --file, reads one saved file.

A reference names the input's statements and marks two kinds of them:

  Labels: FR-A1 to FR-A9, FR-B1 to FR-B10    every labelled statement of the input
  Later release: FR-A7, FR-A9                statements the input puts in a later release
  Area: FR-G1 (FR-G2 to FR-G5)               a statement that names a whole area, and its detail statements

Each statement is counted once, as the first of these that holds:

- requirement: the `<!-- Source: ... -->` comment of a written requirement names its label;
- question: the Source comment of a question names it, open or closed;
- stated: the file names it anywhere else, or the reply does: a reason given for leaving it out;
- area: an Area statement that nothing names, with a detail statement that a requirement or a question names;
- lost: none of these.

A label is letters and a number (`FR-A7`, `PL-07`), and a range names every label in it when both ends are
written in full (`FR-A2 to FR-A7`, `FR-A2–FR-A7`). The count is by label, so it checks the
trace and not the meaning: whether a requirement that cites a row says what the row says is read by hand.
Python 3 standard library only.
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LINE = re.compile(r"^((?:FR|NFR|Q)-\d+): (.*)$")
SOURCE = re.compile(r"<!--\s*Source:(.*?)-->")
LABEL = re.compile(r"\b([A-Za-z]+(?:-[A-Za-z]+)*-?)(\d+)\b")
RANGE = re.compile(LABEL.pattern + r"\s*(?:to|through|–|—|-|\.\.+)\s*" + LABEL.pattern)
KINDS = ["requirement", "question", "stated", "area", "lost"]


def mentions(text):
    """The labels a text names, as {(stem, number): label as written}, with every label of a range. A label is
    a stem and a number (`PL-07`, `FR-A7`); a range joins two labels of one stem (`FR-A2 to FR-A7`)."""
    found = {}
    for m in RANGE.finditer(text):
        stem, low, high = m.group(1), m.group(2), m.group(4)
        if m.group(3).upper() == stem.upper() and int(low) < int(high):
            for n in range(int(low), int(high) + 1):
                found.setdefault((stem.upper(), n), f"{stem}{n:0{len(low)}d}")
    for m in LABEL.finditer(text):
        found.setdefault((m.group(1).upper(), int(m.group(2))), m.group(0))
    return found


def read_reference(text):
    """{"labels": {key: label}, "later": set of keys, "areas": {key: set of the keys of its detail}}."""
    line = re.search(r"^Labels: (.+)$", text, re.M)
    labels = dict(sorted(mentions(line.group(1)).items())) if line else {}
    if not labels:
        raise ValueError("reference.md needs a `Labels:` line, such as `Labels: FR-A1 to FR-A9, FR-B1 to FR-B10`")
    later = re.search(r"^Later release: (.+)$", text, re.M)
    areas = {}
    for area, details in re.findall(r"^Area: (\S+) \((.+)\)$", text, re.M):
        areas[next(iter(mentions(area)))] = set(mentions(details))
    reference = {"labels": labels, "later": set(mentions(later.group(1))) if later else set(), "areas": areas}
    for name, group in [("Later release", reference["later"]), *[("Area", {a} | d) for a, d in areas.items()]]:
        if not group <= set(labels):
            raise ValueError(f"reference.md: a `{name}:` line names a label that `Labels:` does not")
    return reference


def count(reference, file_text, reply=""):
    """Each statement's kind, and the file's written requirements and questions."""
    in_requirement, in_question, written, questions = set(), set(), 0, 0
    rest = [reply]
    for line in file_text.splitlines():
        found = LINE.match(line)
        if not found:
            rest.append(line)
            continue
        cited = set(mentions(" ".join(SOURCE.findall(line))))
        rest.append(SOURCE.sub("", line))
        if found.group(1).startswith("Q"):
            questions += 1
            in_question |= cited
        elif not found.group(2).startswith("Withdrawn"):
            written += 1
            in_requirement |= cited
    stated = set(mentions("\n".join(rest)))
    kinds = {}
    for n in reference["labels"]:
        if n in in_requirement:
            kinds[n] = "requirement"
        elif n in in_question:
            kinds[n] = "question"
        elif n in stated:
            kinds[n] = "stated"
        elif reference["areas"].get(n, set()) & (in_requirement | in_question):
            kinds[n] = "area"
        else:
            kinds[n] = "lost"
    return {"kinds": kinds, "requirements": written, "questions": questions}


def row(name, reference, counted):
    kinds = counted["kinds"]
    lost = [n for n, kind in kinds.items() if kind == "lost"]
    first = [n for n in lost if n not in reference["later"]]
    cells = [name, len(kinds), counted["requirements"], counted["questions"],
             *[sum(1 for kind in kinds.values() if kind == k) for k in KINDS], len(first),
             ", ".join(reference["labels"][n] + ("*" if n in reference["later"] else "") for n in lost) or "None"]
    return "| " + " | ".join(str(cell) for cell in cells) + " |"


HEADER = ("| Reply | Statements | Requirements written | Questions | In a requirement | In a question only | "
          "Stated only | Area rows covered by their detail | Lost | Lost, of the first release | "
          "Lost labels (* a later release) |\n|---|---|---|---|---|---|---|---|---|---|---|")


def saved_files(run_dir, name):
    """An input's saved requirements files with their replies, in run order."""
    folders = sorted(run_dir.glob(f"{name}-r*.files"), key=lambda p: int(p.stem.rsplit("-r", 1)[1]))
    single = run_dir / f"{name}.files"
    found = []
    for folder in folders or ([single] if single.is_dir() else []):
        files = sorted(folder.rglob("requirements.md"))
        reply = folder.with_suffix(".md")
        found.append((folder.stem, files[0] if files else None, reply.read_text() if reply.is_file() else ""))
    return found


def main(argv):
    if argv[:1] == ["--file"] and len(argv) in (3, 4):
        reference = read_reference(Path(argv[2]).read_text())
        reply = Path(argv[3]).read_text() if len(argv) == 4 else ""
        print(HEADER)
        print(row(argv[1], reference, count(reference, Path(argv[1]).read_text(), reply)))
        return 0
    if not argv or argv[0].startswith("-"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    references = {p.parent.name: read_reference(p.read_text()) for p in sorted(HERE.glob("*/reference.md"))
                  if re.search(r"^Labels: ", p.read_text(), re.M)}
    rows = 0
    print(HEADER)
    for label in argv:
        for name, reference in references.items():
            for reply_name, path, reply in saved_files(HERE.parent / "runs" / f"bench-{label}", name):
                rows += 1
                if path is None:
                    print(f"| {label}/{reply_name} | {len(reference['labels'])} | no file saved | | | | | | | | |")
                else:
                    print(row(f"{label}/{reply_name}", reference, count(reference, path.read_text(), reply)))
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
