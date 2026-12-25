#!/usr/bin/env python3
"""Drive a build-feature run: decide each step, check each subagent's reply, and print the summary.

Usage: python3 drive.py start [--feature NAME | --path PATH] [--ids IDS] [--check] [--root DIR]
       python3 drive.py next --state FILE
       python3 drive.py no-subagents --state FILE
       python3 drive.py show --state FILE

start finds requirements.md, picks the requirements to build, checks the working tree, and switches to the
slice's branch. next reads the reply saved at the path that the last `save` line named. They print one of:

  agent          start a subagent with the prompt between <<< and >>>, write its reply to the path after
                 `save`, then run the command after `then`
  finish         the run is over: write the line after `say`, then run the command after `then`
  reply          the lines after it are the whole reply

no-subagents ends a run whose agent cannot start one. show prints the reply of a finished run. finish does not
print it: an agent that has the summary but was not made to write a line first puts one on top of its reply.

A round is: build, try to break it, verify-spec. A requirement that a try broke, or that verify-spec finds
unmet, partial, or untested, is reworked in the next round, up to build_max_rework_rounds (default 2). An
unusable reply is asked for once more, then ends the run. A builder's stop in its own words is asked for once
more too, so that it names the requirement and the next step. A try that ran nothing is asked for once more, then
accepted and shown in the summary. The state is a JSON file in the system temp folder.

--ids takes IDs and ranges: "FR-001 to FR-004, NFR-002". Without it every requirement that is not blocked is
built, unless there are more than 30. --check is for a feature that was built in slices: the run starts with the
try, on every requirement that is not blocked, however many, and builds only what the checks find. Settings come from .agent-skills-config.yaml in the project root, else
from ~/.agent-skills-config.yaml. Exits 2 on a usage error. Python 3 standard library only.
"""

import argparse
import json
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_reply  # noqa: E402  (this skill's copy of build-phase's reply parser)

SKILL = Path(__file__).resolve().parent.parent
CONFIG = ".agent-skills-config.yaml"
FILE = "requirements.md"
# A judgement, not a measurement: more than this is too much for one branch to review.
MOST_UNNAMED = 30
REQ = re.compile(r"^((?:FR|NFR)-\d+):(.*)$", re.M)
ID = r"(?:FR|NFR)-\d+"
RERUN = "then run build-feature again."
# The forms of a builder's stop, as references/builder.md gives them.
STOPS = [rf"{ID} does not say .+\. Settle (?:it|them) with write-spec, {re.escape(RERUN)}",
         rf".+ (?:is|are) not available \(.+\)\. Make it available, {re.escape(RERUN)}", r".+ fails: .+"]


# --- the project -------------------------------------------------------------------------------------------

def git(root, *args):
    """(succeeded, output) of a git command."""
    try:
        out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    except OSError:
        return False, ""
    return out.returncode == 0, out.stdout.rstrip("\n")


def setting(root, home, key, default=""):
    """The value of a top-level `key: value` line in the project's config, else in the user's."""
    for folder in (root, home):
        try:
            text = (folder / CONFIG).read_text()
        except OSError:
            continue
        m = re.search(rf"^{re.escape(key)}:[ \t]*(.*)$", text, re.M)
        value = m.group(1).strip() if m else ""
        if value[:1] in ("'", '"') and len(value) > 1 and value[-1] == value[0]:
            value = value[1:-1]
        else:
            value = "" if value.startswith("#") else re.sub(r"\s+#.*$", "", value).strip()
        if value:
            return value
    return default


def default_branch(root, home):
    """base_branch, else the branch origin/HEAD names, else main, else master; "" when none of them exists."""
    ok, head = git(root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    named = [setting(root, home, "base_branch"), head.partition("/")[2] if ok else "", "main", "master"]
    return next((b for b in named if b and exists(root, b)), "")


def exists(root, branch):
    return git(root, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")[0]


def changes(root):
    """[(status, path)] of the working tree, without the user's settings file."""
    _, out = git(root, "status", "--porcelain")
    found = [(line[:2], line[3:].strip('"')) for line in out.splitlines()]
    return [(status, path) for status, path in found if path != CONFIG]


def head(root):
    return git(root, "rev-parse", "HEAD")[1]


# --- the slice ---------------------------------------------------------------------------------------------

def requirements(text):
    """{ID: the question that blocks it, or ""} in file order."""
    found = {}
    for req, sentence in REQ.findall(text):
        blocked = re.search(r"Blocked by (Q-\d+)", sentence)
        found.setdefault(req, blocked.group(1) if blocked else "")
    return found


def pick(text, listed, shown):
    """(IDs in file order, None) for the user's words, or (None, why not)."""
    order, wanted = list(listed), []
    rest = text
    for m in re.finditer(rf"({ID})(?:\s*(?:to|through|-|–|\.\.\.?)\s*({ID}|\d+))?", text):
        first, last = m.group(1), m.group(2)
        if last and last.isdigit():
            last = f"{first.split('-')[0]}-{last}"
        for req in filter(None, (first, last)):
            if req not in listed:
                return None, f"No requirement {req} in {shown}."
        if last:
            a, b = order.index(first), order.index(last)
            if first.split("-")[0] != last.split("-")[0] or a > b:
                return None, f"{first} to {last} is not a range of {shown}. Name the IDs, {RERUN}"
            kind = first.split("-")[0]
            # A range takes what can be built; only an ID named by itself must not be blocked.
            wanted += [r for r in order[a:b + 1] if r.split("-")[0] == kind and (not listed[r] or r in (first, last))]
        else:
            wanted.append(first)
        rest = rest.replace(m.group(0), " ", 1)
    if not wanted or re.search(r"\w", re.sub(r"\band\b", " ", rest)):
        return None, f"Cannot read {text!r} as requirement IDs. Name them as FR-001 or FR-001 to FR-004, {RERUN}"
    for req in wanted:
        if listed[req]:
            return None, f"{req} is blocked by {listed[req]}. Answer it with write-spec, {RERUN}"
    return [r for r in order if r in wanted], None


def label(ids, listed):
    """The IDs as short text: runs that follow each other in the file become `FR-001 to FR-004`."""
    order, runs = list(listed), []
    for req in ids:
        if runs and order.index(req) == order.index(runs[-1][-1]) + 1 and req.split("-")[0] == runs[-1][-1].split("-")[0]:
            runs[-1].append(req)
        else:
            runs.append([req])
    return ", ".join(r[0] if len(r) == 1 else f"{r[0]}, {r[1]}" if len(r) == 2 else f"{r[0]} to {r[-1]}" for r in runs)


def slug(ids, every):
    """The branch's last part: `build` for the whole file, else the slice's first and last ID."""
    if ids == every:
        return "build"
    return ids[0].lower() if len(ids) == 1 else f"{ids[0]}-to-{ids[-1]}-{len(ids)}".lower()


# --- replies of the subagents ------------------------------------------------------------------------------

def one_line(text):
    return re.sub(r"\s+", " ", text).strip()


def read_build(text, ids):
    """{"kind": "done", "by_hand": {ID: check}}, {"kind": "stop", "reason"}, or {"kind": "invalid", "problems"}."""
    lines = parse_reply.lines_of(text)
    # The stop reason counts only without a report: a finished build that mentions one is judged by its report.
    built = [l for l in lines if l.startswith("Built: ")]
    if not built:
        stops = [l for l in lines if l.startswith("Stopped: ")]
        if stops:
            return {"kind": "stop", "reason": one_line(stops[0][len("Stopped: "):])}
        return parse_reply.invalid("neither a Built line nor a Stopped line")
    problems = [f"no {name} line" for name in ("Check", "Commit") if not any(l.startswith(name + ": ") for l in lines)]
    missing = [r for r in ids if r not in re.findall(ID, built[0])]
    if missing:
        problems.append("the Built line leaves out " + ", ".join(missing))
    by_hand = {}
    for line in lines:
        m = re.match(rf"By hand: ({ID}): (.+)$", line)
        if m and m.group(1) in ids:
            by_hand[m.group(1)] = one_line(m.group(2))
    return parse_reply.invalid(*problems) if problems else {"kind": "done", "by_hand": by_hand}


def read_try(text, ids):
    """{"kind": "tried", "ran", "fails": [[ID, what]], "notes": [...], "extra": [...]} or invalid."""
    lines = parse_reply.lines_of(text)
    ran = [l for l in lines if re.match(r"Ran: |Not run: ", l)]
    if len(ran) != 1:
        return parse_reply.invalid("expected one `Ran:` line, or `Not run: <reason>` alone")
    fails, problems = [], []
    for line in lines:
        m = re.match(rf"FAIL ({ID}): (.+)$", line)
        if m and m.group(1) in ids:
            fails.append([m.group(1), one_line(m.group(2))])
        elif line.startswith("FAIL"):
            problems.append(f"not `FAIL <an ID of the slice>: <what happened>`: {line[:80]}")
    if ran[0].startswith("Not run: ") and fails:
        problems.append("FAIL lines beside `Not run:`")
    if problems:
        return parse_reply.invalid(*problems)
    text = "not run: " + ran[0][len("Not run: "):] if ran[0].startswith("Not run: ") else ran[0][len("Ran: "):]
    return {"kind": "tried", "ran": one_line(text), "fails": fails,
            "notes": [one_line(l[len("NOTE: "):]) for l in lines if l.startswith("NOTE: ")],
            "extra": [one_line(l[len("EXTRA: "):]) for l in lines if l.startswith("EXTRA: ")]}


def verify_gaps(rows, by_hand):
    """The rows a rework can close: unmet, partial, and untested unless only a person can check it."""
    return [r for r in rows if r["verdict"] in ("unmet", "partial") or (r["verdict"] == "untested" and r["id"] not in by_hand)]


# --- the run -----------------------------------------------------------------------------------------------

class Run:
    """One run's state, kept in a JSON file between commands."""

    def __init__(self, state, path):
        self.s, self.path = state, Path(path)

    @classmethod
    def load(cls, path):
        return cls(json.loads(Path(path).read_text()), path)

    def save(self):
        self.path.write_text(json.dumps(self.s, indent=2))

    @property
    def root(self):
        return Path(self.s["root"])

    def agent(self, step, problems=(), rejected_gaps=None):
        """Ask for a subagent: remember which reply is awaited and print its prompt."""
        s = self.s
        s["step"], s["retry"], s["asked"] = step, bool(problems), s["asked"] + 1
        s["rejected_gaps"] = rejected_gaps or {}
        s["head"] = head(self.root)
        s["save"] = str(self.path.parent / f"{s['asked']:02}-{step}.md")
        self.save()
        return f"agent\n<<<\n{self.prompt(step, problems)}\n>>>\nsave {s['save']}\nthen {self.command('next')}"

    def command(self, name):
        return f"python3 {shlex.quote(str(Path(__file__).resolve()))} {name} --state {shlex.quote(str(self.path))}"

    def over(self):
        return f"finish\nsay The run is over.\nthen {self.command('show')}"

    def prompt(self, step, problems):
        s, ids = self.s, ", ".join(self.s["ids"])
        if step == "verify":
            # Nothing is added on a retry: verify-spec's reply must not follow this skill's wording.
            return f"Call the Skill tool with verify-spec. Verify {ids} of {s['file']}. Reply as the skill says."
        rules = {"build": "builder.md", "try": "breaker.md"}[step]
        text = [f"Read {SKILL / 'references' / rules} in full, then do what it says for these requirements of {s['file']}: {ids}.",
                f"The project is the current directory, on the branch {s['branch']}."]
        if step == "try" and not s["check"]:
            text.append(f"The build started from the commit {s['start']}.")
        if step == "build" and s["findings"]:
            text += ["This is a rework. The checks of the last build found:"] + [f"- {f}" for f in s["findings"]]
        if problems:
            text.append(f"An earlier agent did this, but its result was not usable: {'; '.join(problems)}. "
                        "Check what is there, finish it, and reply in the exact form.")
        return "\n".join(text + ["Your last message is only the reply that file describes."])

    def finish(self, stopped=None):
        """The summary, kept in the state for show."""
        s = self.s
        rounds = s["round"]
        lines = [f"Build of {s['feature']}: {'stopped' if stopped else 'done'}", f"Branch: {s['branch']}", f"Slice: {s['label']}",
                 f"Rework: {rounds} round{'' if rounds == 1 else 's'}", f"Tried: {s['tried']}", f"Verify: {s['verify']}"]
        lines += [f"Check by hand: {i}: {c}" for i, c in s["by_hand"].items() if i in s["untested"]]
        lines += [f"Noticed: {n}" for n in s["notes"]]
        lines += [f"Extra: {e}" for e in s["extra"]]
        left = [p for status, p in changes(self.root) if status == "??"]
        if left:
            lines.append("Untracked: " + ", ".join(left))
        if stopped:
            lines.append(f"Stopped: {stopped}")
        elif s["check"] and s["default"] and git(self.root, "merge-base", "--is-ancestor", "HEAD", s["default"])[0]:
            lines.append(f"Next: nothing to push, {s['default']} has it all")
        else:
            then = f". When every requirement is built, run build-feature {s['feature']} check" if s["part"] else ""
            lines.append(f'Next: push {s["branch"]}, open a PR titled "{s["feature"]}: {s["label"]}", and run /code-review{then}')
        s["reply"], s["step"] = "\n".join(lines), "over"
        self.save()
        return self.over()

    def unusable(self, problems, rejected_gaps=None):
        """Ask once more for a step's reply, then give up."""
        step = self.s["step"]
        if self.s["retry"]:
            if step == "verify":
                self.s["verify"] = "no usable report"
            who = {"build": "the build", "try": "the try", "verify": "verify-spec"}[step]
            return self.finish(f"{who} gave no usable reply twice: {'; '.join(problems)}")
        return self.agent(step, problems, rejected_gaps)

    def next(self):
        s = self.s
        if s["step"] == "over":
            return self.over()
        try:
            text = Path(s["save"]).read_text()
        except OSError:
            return f"ask-again\nNo reply at {s['save']}. Write the subagent's reply there, every line, then run this again."
        branch = git(self.root, "branch", "--show-current")[1] or "none"
        if branch != s["branch"]:
            return self.finish(f"the {s['step']} step left the branch {s['branch']} for {branch}. Check both branches, {RERUN}")
        return {"build": self.after_build, "try": self.after_try, "verify": self.after_verify}[s["step"]](text)

    def after_build(self, text):
        s, result = self.s, read_build(text, self.s["ids"])
        spec = str(Path(s["file"]).parent)
        _, touched = git(self.root, "diff", "--name-only", s["start"], "--", spec)
        if touched:
            return self.finish(f"the build changed {', '.join(touched.splitlines())}, which only write-spec may change. "
                               f"Undo that change, {RERUN}")
        if result["kind"] == "stop":
            if not s["retry"] and not any(re.fullmatch(p, result["reason"]) for p in STOPS):
                return self.unusable([f"it stopped with `{result['reason']}`, which is none of the Stopped lines the file gives, word for word"])
            left = ", ".join(p for _, p in changes(self.root))
            return self.finish(result["reason"] + (f" Uncommitted: {left}." if left else ""))
        problems = list(result.get("problems", []))
        left = changes(self.root)
        if left:
            problems.append("not committed or left behind: " + ", ".join(p for _, p in left))
        if s["findings"] and head(self.root) == s["head"] and not s["retry"]:
            problems.append("the findings are not fixed: there is no new commit")
        if problems:
            return self.unusable(problems)
        s["by_hand"] = result["by_hand"]
        return self.agent("try")

    def moved(self, step):
        """Why a step that must change nothing changed something, or None."""
        tracked = [p for status, p in changes(self.root) if status != "??"]
        if tracked:
            return f"the {step} step changed {', '.join(tracked)}. Undo that change, {RERUN}"
        if head(self.root) != self.s["head"]:
            return f"the {step} step made a commit. Check the last commits of {self.s['branch']}, {RERUN}"
        return None

    def after_try(self, text):
        s = self.s
        moved = self.moved("try")
        if moved:
            return self.finish(moved)
        result = read_try(text, s["ids"])
        if result["kind"] == "invalid":
            return self.unusable(result["problems"])
        if result["ran"].startswith("not run") and not s["retry"]:
            return self.unusable([f"nothing was tried ({result['ran']})"])
        s["tried"], s["fails"], s["notes"], s["extra"] = result["ran"], result["fails"], result["notes"], result["extra"]
        return self.agent("verify")

    def after_verify(self, text):
        s = self.s
        moved = self.moved("verify")
        if moved:
            return self.finish(moved)
        result = parse_reply.parse_verify(text, ids=s["ids"])
        if result["kind"] == "stop":
            return self.finish(result["line"].replace("then run verify-spec again.", RERUN))
        if result["kind"] == "invalid":
            gaps = {r["id"]: r["verdict"] for r in verify_gaps(result.get("rows", []), s["by_hand"])}
            return self.unusable(result["problems"], gaps)
        gaps = verify_gaps(result["rows"], s["by_hand"])
        verdicts = {r["id"]: r["verdict"] for r in result["rows"]}
        s["verify"] = result["tally"]
        s["untested"] = [i for i, v in verdicts.items() if v == "untested"]
        dropped = [i for i in s["rejected_gaps"] if i in verdicts and i not in [g["id"] for g in gaps]]
        if dropped:
            return self.finish("; ".join(f"verify-spec gave {i} {s['rejected_gaps'][i]} in a rejected report and {verdicts[i]} "
                                         "on the retry" for i in dropped) + f". Check the code, {RERUN}")
        findings = [f"{g['id']} {g['verdict']} (verify-spec): {g['evidence']}" for g in gaps]
        findings += [f"{i} broke when tried: {what}" for i, what in s["fails"]]
        if not findings:
            return self.finish()
        if s["round"] >= s["limit"]:
            open_ids = [i for i in s["ids"] if i in [g["id"] for g in gaps] + [f[0] for f in s["fails"]]]
            rounds = f"{s['limit']} rework round{'' if s['limit'] == 1 else 's'}"
            return self.finish(f"{', '.join(open_ids)} still not met after {rounds}: {'; '.join(findings)}")
        s["findings"], s["round"] = findings, s["round"] + 1
        return self.agent("build")


def early_stop(root, feature, why):
    """The stopped summary of a run that never started."""
    branch = git(root, "branch", "--show-current")[1] or "none"
    return "\n".join(["reply", f"Build of {feature}: stopped", f"Branch: {branch}", "Slice: none", "Rework: 0 rounds",
                      "Tried: not run", "Verify: not run", f"Stopped: {why}"])


def locate(root, home, feature, path):
    """("found", the path as shown), ("ask", question), or ("stop", why)."""
    missing = "No requirements file found at {}. Run write-spec first, " + RERUN
    if path:
        return ("found", path) if (root / Path(path).expanduser()).is_file() else ("stop", missing.format(path))
    spec = setting(root, home, "spec_output_dir").rstrip("/")
    if not spec:
        return "ask", f"Where is {FILE}? Give its path, or set spec_output_dir in {CONFIG}."
    base = root / Path(spec).expanduser()
    if feature:
        shown = f"{spec}/{feature}/{FILE}"
        return ("found", shown) if (base / feature / FILE).is_file() else ("stop", missing.format(shown))
    names = sorted(p.parent.name for p in base.glob(f"*/{FILE}"))
    if len(names) == 1:
        return "found", f"{spec}/{names[0]}/{FILE}"
    if names:
        return "ask", "Which feature: " + ", ".join(names) + "?"
    return "stop", missing.format(f"{spec}/<feature>/{FILE}")


def choose_branch(root, home, feature, name, check=False):
    """Switch to the slice's branch. Returns (branch, None) or (None, why not).

    From the default branch, or a branch of the same feature, the slice gets its own branch; one that exists
    is used again. A slice started on another slice's unmerged branch is cut from it, since it may need that
    code. Any other branch is the user's choice, and the run stays on it. So does a check started on a branch
    of the feature, since that branch holds what it checks."""
    prefix = setting(root, home, "branch_prefix")
    current, default = git(root, "branch", "--show-current")[1], default_branch(root, home)
    if not current:
        return None, f"No branch is checked out. Switch to one, {RERUN}"
    family, wanted = f"{prefix}{feature}/", f"{prefix}{feature}/{name}"
    if current == wanted or not (current == default or current.startswith(family)) or (check and current != default):
        return current, None
    if current == default and exists(root, wanted) and git(root, "merge-base", "--is-ancestor", wanted, default)[0]:
        # All of it is merged, so it would only bring back old code.
        args = ["switch", "--no-track", "-C", wanted, default]
    elif exists(root, wanted):
        args = ["switch", wanted]
    else:
        merged = current == default or not default or git(root, "merge-base", "--is-ancestor", current, default)[0]
        args = ["switch", "--no-track", "-c", wanted, (default or current) if merged else current]
    done, _ = git(root, *args)
    return (wanted, None) if done else (None, f"git {' '.join(args)} failed. Fix the branch, {RERUN}")


def start(root, home, feature=None, path=None, ids=None, check=False):
    """The text to print."""
    kind, shown = locate(root, home, feature, path)
    name = feature or (Path(shown).parent.name if kind == "found" or path else "") or "?"
    if kind == "ask":
        return "reply\n" + shown
    if kind == "stop":
        return early_stop(root, name, shown)
    listed = requirements((root / Path(shown).expanduser()).read_text())
    every = [i for i, blocked in listed.items() if not blocked]
    if not every:
        why = f"{shown} has no FR or NFR requirements." if not listed else f"Every requirement in {shown} is blocked by an open question."
        return early_stop(root, name, f"{why} Run write-spec first, {RERUN}")
    if ids:
        chosen, why = pick(ids, listed, shown)
        if why:
            return early_stop(root, name, why)
    elif len(every) > MOST_UNNAMED and not check:
        return f"reply\n{shown} has {len(every)} requirements to build, too many for one branch. Which IDs should this run build?"
    else:
        chosen = every
    if not git(root, "rev-parse", "--verify", "HEAD")[0]:
        return early_stop(root, name, f"This is not a git repository with a commit, which build-feature needs. Make one, {RERUN}")
    dirty = [p for _, p in changes(root)]
    if dirty:
        return early_stop(root, name, f"Uncommitted changes in {', '.join(dirty)}. Commit or stash them, {RERUN}")
    limit = setting(root, home, "build_max_rework_rounds", "2")
    if not limit.isdigit():
        return f"reply\nbuild_max_rework_rounds in {CONFIG} is {limit}, not a whole number. Which number should it be?"
    branch, why = choose_branch(root, home, name, "check" if check else slug(chosen, every), check)
    if why:
        return early_stop(root, name, why)
    # Another branch may hold another version of the file.
    here = root / Path(shown).expanduser()
    now = requirements(here.read_text()) if here.is_file() else {}
    if [i for i in chosen if now.get(i, "missing")]:
        return early_stop(root, name, f"{shown} on the branch {branch} does not have these requirements ready. Bring the branch up to date, {RERUN}")
    state = Path(tempfile.mkdtemp(prefix="build-feature-")) / "state.json"
    run = Run({"root": str(root), "feature": name, "file": shown, "ids": chosen, "label": label(chosen, listed), "branch": branch,
               "limit": int(limit), "round": 0, "asked": 0, "start": head(root), "findings": [], "fails": [], "notes": [],
               "by_hand": {}, "untested": [], "tried": "not run", "verify": "not run", "extra": [], "check": check,
               "part": not check and chosen != every, "default": default_branch(root, home)}, state)
    return run.agent("try" if check else "build")


def main(argv):
    parser = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1].strip().removeprefix("Usage: "))
    commands = parser.add_subparsers(dest="command", required=True)
    begin = commands.add_parser("start")
    where = begin.add_mutually_exclusive_group()
    where.add_argument("--feature")
    where.add_argument("--path")
    begin.add_argument("--ids")
    begin.add_argument("--check", action="store_true")
    begin.add_argument("--root")
    for name in ("next", "no-subagents", "show"):
        commands.add_parser(name).add_argument("--state", required=True)
    args = parser.parse_args(argv)
    if args.command == "start":
        if args.feature is not None and (not args.feature.strip() or "/" in args.feature or args.feature in (".", "..")):
            parser.error("--feature is a folder name, without a slash")
        ok, top = git(Path.cwd(), "rev-parse", "--show-toplevel")
        root = Path(args.root).resolve() if args.root else Path(top) if ok else Path.cwd()
        print(start(root, Path.home(), args.feature, args.path, args.ids, args.check))
        return 0
    try:
        run = Run.load(args.state)
    except (OSError, ValueError) as e:
        parser.error(f"cannot read the state file {args.state}: {e}")
    if args.command == "next":
        print(run.next())
    elif args.command == "no-subagents":
        print(run.finish("This agent cannot start subagents, which build-feature needs."))
    elif "reply" in run.s:
        print("reply\n" + run.s["reply"])
    else:
        parser.error("the run is not over: run next")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
