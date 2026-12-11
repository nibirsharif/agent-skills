"""write-tasks' own reply check, run on every case except one with "fires": false.

A reply that reports a saved tasks.md holds three kinds of line and no other, as the reply contract says:
the path line first, then one line per phase, then the blocked lines. Any other line fails, wherever it
is: a sentence on the task count, on the limits, or on how the agent worked.

A reply is taken for a saved one when a line of it starts as a phase line does. The tasks in chat, a stop
line, and a question are not checked here: each case's checks.json does that.
"""

import re

PATH = r"Saved \S*tasks\.md\."
PHASE = r"Phase \d+: \d+ tasks? \((?:FR|NFR)-\d+(?:, (?:FR|NFR)-\d+)*\)"
BLOCKED = r"Blocked: \S.*"


def is_saved(reply):
    return re.search(r"^Phase \d+: \d+ tasks?\b", reply, re.M) is not None


def check(reply):
    if not is_saved(reply):
        return []
    lines = [line.rstrip() for line in reply.strip().splitlines() if line.strip()]
    failures = []
    if not re.fullmatch(PATH, lines[0]):
        failures.append(f"saved reply: the first line is not the path line: {lines[0][:80]}")
    for line in lines[1:]:
        if not re.fullmatch(f"{PHASE}|{BLOCKED}", line):
            failures.append(f"saved reply: not the path line, a phase line, or a blocked line: {line[:80]}")
    return failures
