#!/usr/bin/env python3
"""Score the size inputs: what a requirements file loses as the input grows.

Usage: python3 evals/write-spec/benchmark/sizes.py <label>

The size inputs (size-020 to size-160) hold the same labelled rows, 20 an area, so a score that falls from one
size to the next is the size's doing. <label> is a bench.py run of them with write-spec.

For each saved requirements file the table gives:

- the written requirements and the questions, and the rows that no line names, counted as lost.py counts them;
- gaps: of the rows the reference lists under `Gaps:`, which a requirement cannot be written from as they stand,
  how many a question names (asked), how many only a requirement names (decided: the file chose for the user),
  and how many nothing names or only a line outside sections 3 to 5 (not asked);
- coverage gaps: the questions whose Source comment says `coverage gap in <ID>`, which ask about a case the
  written requirements make possible and no row decides. No reference lists them, so the count is a size and
  not a score: what it shows is how many a file asks for each requirement it wrote;
- the first area: the requirements and the questions that name a row of the input's first 20, the rows every
  size holds, so that the same rows can be compared across sizes, and the coverage-gap questions about one of
  those requirements;
- the first trace: the rows trace.py printed as MISSING on its first run, which the first pass passed over;
- how the file was written (`Write`, or `script` when no Write call wrote it), the output tokens, the minutes,
  and the cost.

Python 3 standard library only.
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lost  # noqa: E402

FIRST_AREA = 20


def read_reference(text):
    """lost.py's reference, with "gaps": the keys of the rows on its `Gaps:` line."""
    reference = lost.read_reference(text)
    gaps = re.search(r"^Gaps: (.+)$", text, re.M)
    reference["gaps"] = set(lost.mentions(gaps.group(1))) if gaps else set()
    return reference


def cited(file_text):
    """{ID: the keys of the labels its Source comment names} for every FR, NFR, and Q line that is not withdrawn."""
    found = {}
    for line in file_text.splitlines():
        m = lost.LINE.match(line)
        if m and not m.group(2).startswith("Withdrawn"):
            found[m.group(1)] = set(lost.mentions(" ".join(lost.SOURCE.findall(line))))
    return found


def score_file(reference, file_text, reply=""):
    counted = lost.count(reference, file_text, reply)
    by_line = cited(file_text)
    in_requirement = set().union(*[keys for ident, keys in by_line.items() if not ident.startswith("Q")], set())
    in_question = set().union(*[keys for ident, keys in by_line.items() if ident.startswith("Q")], set())
    gaps = reference["gaps"]
    coverage = sum(1 for line in file_text.splitlines()
                   if line.startswith("Q-") and re.search(r"coverage gap", " ".join(lost.SOURCE.findall(line)), re.I))
    first = set(list(reference["labels"])[:FIRST_AREA])
    kinds = counted["kinds"]
    return {
        "statements": len(kinds), "requirements": counted["requirements"], "questions": counted["questions"],
        "lost": sum(1 for k in kinds.values() if k == "lost"),
        "lost_first": sum(1 for n, k in kinds.items() if k == "lost" and n not in reference["later"]),
        "gaps": len(gaps), "asked": len(gaps & in_question), "decided": len((gaps & in_requirement) - in_question),
        "coverage": coverage,
        "first_coverage": sum(1 for line in file_text.splitlines() if line.startswith("Q-") and any(
            by_line.get(ident, set()) & first for source in lost.SOURCE.findall(line) if re.search(r"coverage gap", source, re.I)
            for ident in re.findall(r"\b(?:FR|NFR)-\d+", source))),
        "first_requirements": sum(1 for i, keys in by_line.items() if not i.startswith("Q") and keys & first),
        "first_questions": sum(1 for i, keys in by_line.items() if i.startswith("Q") and keys & first),
    }


def events(transcript):
    for line in transcript.splitlines():
        if line.strip().startswith("{"):
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict):
                yield event


def read_transcript(transcript, target="requirements.md"):
    """How the file was written, and the MISSING lines of the first trace.py run (None when it never ran)."""
    wrote, shell, trace_ids, first_trace = False, False, [], None
    for event in events(transcript):
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            given = block.get("input") or {}
            if block.get("type") == "tool_use":
                if block.get("name") == "Write" and str(given.get("file_path", "")).endswith(target):
                    wrote = True
                if block.get("name") == "Bash":
                    shell = True
                    if "trace.py" in str(given.get("command", "")):
                        trace_ids.append(block.get("id"))
            elif block.get("type") == "tool_result" and first_trace is None and block.get("tool_use_id") in trace_ids:
                body = block.get("content")
                body = " ".join(str(b.get("text", "")) for b in body if isinstance(b, dict)) if isinstance(body, list) else str(body)
                if "labelled statements" in body:
                    first_trace = len(re.findall(r"^MISSING ", body, re.M))
    return ("Write" if wrote else "script" if shell else "not known"), first_trace


def run_stats(path):
    """(output tokens, minutes, cost) from the .json bench.py saved beside a reply."""
    try:
        stats = json.loads(path.read_text())
    except (OSError, ValueError):
        return "", "", ""
    usage = stats.get("usage") or {}
    return (usage.get("output_tokens", ""), f"{stats.get('duration_ms', 0) / 60000:.0f}",
            f"${stats.get('total_cost_usd', 0):.2f}")


FILE_HEADER = ("| Reply | Rows | Requirements | Questions | Lost | Lost, first release | Gaps asked | Gaps decided | "
               "Coverage-gap questions | First area: requirements | First area: questions | First area: coverage-gap questions | First trace: missing | Written with | "
               "Output tokens | Minutes | Cost |\n" + "|---" * 17 + "|")


def table_row(cells):
    return "| " + " | ".join("" if cell is None else str(cell) for cell in cells) + " |"


def main(argv):
    if len(argv) != 1 or argv[0].startswith("-"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    runs = HERE.parent / "runs" / f"bench-{argv[0]}"
    references = {p.parent.name: read_reference(p.read_text()) for p in sorted(HERE.glob("*/reference.md"))
                  if re.search(r"^Gaps: ", p.read_text(), re.M)}
    rows = []
    for name, reference in references.items():
        for reply_name, path, reply in lost.saved_files(runs, name):
            how, first_trace = read_transcript((runs / f"{reply_name}.jsonl").read_text()
                                               if (runs / f"{reply_name}.jsonl").is_file() else "")
            stats = run_stats(runs / f"{reply_name}.json")
            if path is None:
                rows.append(table_row([reply_name, len(reference["labels"]), "no file saved", *[""] * 10, how, *stats]))
                continue
            s = score_file(reference, path.read_text(), reply)
            rows.append(table_row([reply_name, s["statements"], s["requirements"], s["questions"], s["lost"], s["lost_first"],
                                   f"{s['asked']} of {s['gaps']}", s["decided"], s["coverage"], s["first_requirements"],
                                   s["first_questions"], s["first_coverage"], "not run" if first_trace is None else first_trace, how, *stats]))
    if not rows:
        print(f"No size replies in {runs}", file=sys.stderr)
        return 1
    print(FILE_HEADER)
    print("\n".join(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
