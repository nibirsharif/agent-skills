"""build-feature's own reply checks, run on every case except one with "fires": false.

The reply is the summary drive.py printed and nothing else, its lines in the contract's order, or one of the
script's questions alone. Each failure starts with what is wrong: "summary" or "outside the summary".
"""

import re

# In the contract's order: (label, pattern, required).
LINES = [
    ("Build of", r"Build of \S+: (?:done|stopped)", True),
    ("Branch", r"Branch: \S+", True),
    ("Slice", r"Slice: .+", True),
    ("Rework", r"Rework: (?:1 round|\d+ rounds)", True),
    ("Tried", r"Tried: .+", True),
    ("Verify", r"Verify: .+", True),
    ("Check by hand", r"Check by hand: (?:FR|NFR)-\d+: .+", False),
    ("Noticed", r"Noticed: .+", False),
    ("Extra", r"Extra: .+", False),
    ("Untracked", r"Untracked: .+", False),
    ("Stopped", r"Stopped: .+", False),
    ("Next", r"Next: (?:push \S+, open a PR titled \".+\", and run /code-review"
             r"(?:\. When every requirement is built, run build-feature \S+ check)?|nothing to push, \S+ has it all)", False),
]
ASKS = [
    r"Where is requirements\.md\? Give its path, or set spec_output_dir in \.agent-skills-config\.yaml\.",
    r"Which feature: .+\?",
    r"\S+ has \d+ requirements to build, too many for one branch\. Which IDs should this run build\?",
    r"build_max_rework_rounds in \.agent-skills-config\.yaml is .+, not a whole number\. Which number should it be\?",
]


def check(reply):
    lines = [l.strip() for l in reply.strip().splitlines() if l.strip()]
    if len(lines) == 1 and any(re.fullmatch(p, lines[0]) for p in ASKS):
        return []
    problems, order = [], []
    for line in lines:
        at = next((i for i, (_, pattern, _) in enumerate(LINES) if re.fullmatch(pattern, line)), None)
        if at is None:
            problems.append(f"outside the summary: {line[:80]}")
        else:
            order.append(at)
    names = [LINES[i][0] for i in order]
    problems += [f"summary: {names.count(name)} {name} lines" for name, _, needed in LINES if needed and names.count(name) != 1]
    if order != sorted(order):
        problems.append("summary: the lines are not in the contract's order")
    ends = [n for n in names if n in ("Stopped", "Next")]
    wanted = ["Stopped"] if any(re.fullmatch(r"Build of \S+: stopped", l) for l in lines) else ["Next"]
    if ends != wanted:
        problems.append(f"summary: it ends with {ends or 'neither a Stopped nor a Next line'}, not {wanted}")
    return problems
