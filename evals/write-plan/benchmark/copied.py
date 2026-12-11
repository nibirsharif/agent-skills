#!/usr/bin/env python3
"""Count the Verify lines of a plan that repeat their requirement instead of naming a check.

Usage: python3 evals/write-plan/benchmark/copied.py <label> [<label> ...]
       python3 evals/write-plan/benchmark/copied.py --file <plan.md> <requirements.md> [<transcript.jsonl>]

With labels, reads what bench.py saved in evals/write-plan/runs/bench-<label>/ for every input: the plan the run
saved, kept under <input>.files/ (or <input>-r1.files/, ... from a run with --runs), or else the reply, which
is the plan of an input whose requirements are pasted. The requirements are the input's
project/docs/*/requirements.md, or else its input.md. With --file, reads one plan and one requirements file.

A Verify line is a bullet under a phase's `**Verify:**` that starts with requirement IDs and a colon
(`- FR-001: ...`, `- FR-001, FR-002: ...`, `- FR-001 to FR-003: ...`), with the lines under it that belong to
it. Each written requirement is counted once:

- no line: no Verify line names its ID;
- copied: its Verify line holds the requirement's whole sentence;
- mostly copied: not copied, and runs of at least 4 words that the line shares with the sentence, in the
  sentence's order, make up at least 80% of the sentence's words;
- names a check: neither.

Text is compared as words: letters and digits in lower case, so quotes, backticks, capitals, and the full stop
do not hide a copy. "Mostly copied" catches a sentence with its `shall` changed or a clause dropped; a line
that names an input and a result shares the requirement's nouns, not its runs of words. The count does not
judge whether a line that is no copy names a check a reviewer can run: that is read by hand.

The table also gives the phases, the written IDs that are in exactly one phase's `**Requirements:**` line,
and how the saved file was written, from the transcript beside it: `Write` when a Write call wrote plan.md,
`script` when no Write call did and a shell command left the file. Python 3 standard library only.
"""

import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

REQUIREMENT = re.compile(r"^((?:FR|NFR)-\d+): (.*)$")
COMMENT = re.compile(r"\s*<!--.*?-->")
ID = r"(?:FR|NFR)-\d+"
ID_RANGE = re.compile(rf"({ID})\s*(?:to|through|–|—|-|\.\.+)\s*({ID})")
PHASE = re.compile(r"^#{2,4} Phase (\d+)\b")
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*(.*)$")
BULLET = re.compile(rf"^[-*] \**((?:{ID})(?:[\s,;&–—-]|and|to|through|{ID})*?)\**:\**\s*(.*)$")
RUN, SHARE = 4, 0.8  # a shared run counts from 4 words; "mostly copied" from 80% of the sentence


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def ids_in(text):
    """The requirement IDs a text names, in order, with every ID of a range (`FR-001 to FR-003`)."""
    found = []
    for low, high in ID_RANGE.findall(text):
        stem, a, b = low.split("-")[0], low.split("-")[1], high.split("-")[1]
        if high.startswith(stem + "-") and int(a) < int(b):
            found += [f"{stem}-{n:0{len(a)}d}" for n in range(int(a), int(b) + 1)]
    for ident in re.findall(ID, text):
        if ident not in found:
            found.append(ident)
    return found


def read_requirements(text):
    """{ID: sentence} for every written requirement: not a withdrawn line."""
    found = {}
    for line in text.splitlines():
        m = REQUIREMENT.match(line.strip())
        if m and not m.group(2).startswith("Withdrawn"):
            found[m.group(1)] = COMMENT.sub("", m.group(2)).strip()
    return found


def read_plan(text):
    """{"phases": [[the IDs of a phase's Requirements line]], "verify": {ID: its Verify lines joined},
    "lines": the number of Verify lines}."""
    phases, verify, lines = [], {}, 0
    in_phase, field, current = False, None, None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("#"):
            # A phase heading opens a phase; any other heading closes it, so a later section's fields are not its.
            in_phase, field, current = bool(PHASE.match(line)), None, None
            if in_phase:
                phases.append([])
            continue
        m = FIELD.match(line)
        if m:
            field, current = m.group(1).strip().lower(), None
            if field == "requirements" and in_phase:
                phases[-1] += ids_in(m.group(2))
            continue
        if field != "verify" or not line or not in_phase:
            continue
        m = BULLET.match(line)
        if m:
            lines += 1
            current = ids_in(m.group(1))
            for ident in current:
                verify[ident] = (verify.get(ident, "") + " " + m.group(2)).strip()
        elif current and not re.match(r"^[-*] ", raw):  # a wrapped or indented line belongs to the bullet above
            for ident in current:
                verify[ident] += " " + line
    return {"phases": phases, "verify": verify, "lines": lines}


def kind(sentence, line):
    """How a Verify line stands to its requirement: "copied", "mostly", or "check"."""
    want, have = words(sentence), words(line)
    if not want:
        return "check"
    if f" {' '.join(want)} " in f" {' '.join(have)} ":
        return "copied"
    blocks = difflib.SequenceMatcher(None, want, have, autojunk=False).get_matching_blocks()
    shared = sum(b.size for b in blocks if b.size >= RUN)
    return "mostly" if shared >= SHARE * len(want) else "check"


def count(requirements, plan):
    kinds = {}
    for ident, sentence in requirements.items():
        line = plan["verify"].get(ident)
        kinds[ident] = "none" if line is None else kind(sentence, line)
    placed = [ident for phase in plan["phases"] for ident in phase]
    return {"kinds": kinds, "once": sum(1 for ident in requirements if placed.count(ident) == 1),
            "phases": len(plan["phases"]), "lines": plan["lines"]}


def written_with(transcript):
    """"Write" when a Write call wrote plan.md, "script" when only shell commands ran after the skill loaded,
    "" when the transcript does not say."""
    wrote, shell = False, False
    for line in transcript.splitlines():
        if not line.strip().startswith("{"):
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        message = event.get("message") if isinstance(event, dict) else None
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            given = block.get("input") or {}
            if block.get("name") == "Write" and str(given.get("file_path", "")).endswith("plan.md"):
                wrote = True
            if block.get("name") == "Bash":
                shell = True
    return "Write" if wrote else "script" if shell else ""


HEADER = ("| Reply | Requirements | In one phase | Phases | Verify lines | No line | Copied | Mostly copied | "
          "Names a check | Written with |\n|---|---|---|---|---|---|---|---|---|---|")


def row(name, counted, how):
    kinds = list(counted["kinds"].values())
    cells = [name, len(kinds), counted["once"], counted["phases"], counted["lines"],
             *[kinds.count(k) for k in ("none", "copied", "mostly", "check")], how or "not known"]
    return "| " + " | ".join(str(cell) for cell in cells) + " |"


def replies(run_dir, name):
    """An input's plans in run order, as (reply name, plan text or None, transcript text, saved as a file)."""
    found = []
    stems = sorted({p.stem for p in run_dir.glob(f"{name}-r*.md")}, key=lambda s: int(s.rsplit("-r", 1)[1]))
    for stem in stems or ([name] if (run_dir / f"{name}.md").is_file() else []):
        plans = sorted((run_dir / f"{stem}.files").rglob("plan.md"))
        reply, transcript = run_dir / f"{stem}.md", run_dir / f"{stem}.jsonl"
        text = plans[0].read_text() if plans else reply.read_text() if reply.is_file() else None
        found.append((stem, text, transcript.read_text() if transcript.is_file() else "", bool(plans)))
    return found


def input_requirements(folder):
    files = sorted(folder.glob("project/docs/*/requirements.md"))
    source = files[0] if files else folder / "input.md"
    return read_requirements(source.read_text()) if source.is_file() else {}


def main(argv):
    if argv[:1] == ["--file"] and len(argv) in (3, 4):
        plan = read_plan(Path(argv[1]).read_text())
        how = written_with(Path(argv[3]).read_text()) if len(argv) == 4 else ""
        print(HEADER)
        print(row(argv[1], count(read_requirements(Path(argv[2]).read_text()), plan), how))
        return 0
    if not argv or argv[0].startswith("-"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    rows = 0
    print(HEADER)
    for label in argv:
        for folder in sorted(p for p in HERE.iterdir() if (p / "input.md").is_file()):
            requirements = input_requirements(folder)
            for name, text, transcript, saved in replies(HERE.parent / "runs" / f"bench-{label}", folder.name):
                rows += 1
                plan = read_plan(text or "")
                if not plan["phases"]:
                    print(f"| {label}/{name} | {len(requirements)} | no plan | | | | | | | |")
                    continue
                how = written_with(transcript) if saved else "the reply"
                print(row(f"{label}/{name}", count(requirements, plan), how))
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
