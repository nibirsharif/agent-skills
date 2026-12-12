"""write-spec's own reply checks: the skill's lint must find no errors, and the reply holds only
requirement lines, draft lines, question lines, the "N more open questions" line, and, as its last
line, the saved line of saving.md: Saved to `<path>`.

A split proposal (splitting.md) is checked as one instead: its first line, its feature lines, the
`In no feature:` line, and its question, and nothing else. When the case holds the document the first
line names, the skill's split.py must find every labelled statement in one feature or in none."""

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("lint", ROOT / "skills" / "write-spec" / "scripts" / "lint.py")
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)


spec = importlib.util.spec_from_file_location("write_spec_split", ROOT / "skills" / "write-spec" / "scripts" / "split.py")
split = importlib.util.module_from_spec(spec)
spec.loader.exec_module(split)

PROPOSAL = re.compile(r"(`[^`]+`|The input) holds (\d+) statements, more than one spec takes\. Proposed features, in build order:")
FEATURE = re.compile(r"- `[a-z0-9]+(?:-[a-z0-9]+)*`: \S.*\.")
QUESTION = "Which feature should I write first, or what should change in the split?"


def check_proposal(lines, case_dir):
    """The failures of a reply whose first line opens a split proposal."""
    failures = []
    if lines[-1].strip() != QUESTION:
        failures.append(f"split proposal: the last line is not the question: {lines[-1][:100]}")
    body = lines[1:-1] if lines[-1].strip() == QUESTION else lines[1:]
    features = [line for line in body if FEATURE.fullmatch(line.strip())]
    none = [line for line in body if re.fullmatch(r"In no feature: \S.*\.", line.strip())]
    if len(features) < 2:
        failures.append("split proposal: fewer than two feature lines")
    if len(none) != 1:
        failures.append("split proposal: it needs one `In no feature:` line")
    for line in body:
        if line not in features and line not in none:
            failures.append(f"split proposal: text outside its lines: {line[:100]}")
            break
    named = PROPOSAL.match(lines[0].strip()).group(1).strip("`")
    documents = [p for folder in ("dirty", "committed", "project") for p in [case_dir / folder / named] if p.is_file()] if case_dir else []
    if documents:
        faults, total, _, _ = split.check(documents[0].read_text(), "\n".join(lines))
        failures += [f"split proposal: {fault}" for fault in faults]
        if str(total) != PROPOSAL.match(lines[0].strip()).group(2):
            failures.append(f"split proposal: the document holds {total} labelled statements, not the count in the first line")
    return failures


LOCATION = "Where should I save the requirements? Give a path, set `spec_output_dir` in `.agent-skills-config.yaml`, or say \"chat only\"."


def check(reply, case_dir=None):
    if reply.strip() == LOCATION:
        return []
    first = [line for line in reply.splitlines() if line.strip()][:1]
    if first and PROPOSAL.match(first[0].strip()):
        return check_proposal([line for line in reply.splitlines() if line.strip()], case_dir)
    failures = []
    linter = lint.Linter(lint.banned_patterns())
    linter.lint("reply", reply)
    for where, level, ident, message in linter.findings:
        if level == "ERROR":
            failures.append(f"lint: {where} {ident}: {message}")

    lines = [line for line in reply.splitlines() if line.strip()]
    # saving.md: after writing a file, the reply ends with this line and no other wording of it.
    if len(lines) > 1 and re.fullmatch(r"Saved to `[^`]+`\.", lines[-1].strip()):
        lines.pop()
    for line in lines:
        if not re.match(r"(FR|NFR|Q)-\d+\b|Draft: |\d+ more open questions after these\b", line):
            failures.append(f"text outside the requirements and questions: {line[:100]}")
            break
    return failures
