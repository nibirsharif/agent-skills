"""write-spec's own reply checks: the skill's lint must find no errors, and the reply holds only
requirement lines, draft lines, question lines, the "N more open questions" line, and, as its last
line, the saved line of saving.md: Saved to `<path>`."""

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("lint", ROOT / "skills" / "write-spec" / "scripts" / "lint.py")
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)


LOCATION = "Where should I save the requirements? Give a path, set `spec_output_dir` in `.agent-skills-config.yaml`, or say \"chat only\"."


def check(reply):
    if reply.strip() == LOCATION:
        return []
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
