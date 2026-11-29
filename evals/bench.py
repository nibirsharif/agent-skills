#!/usr/bin/env python3
"""Run a skill's benchmark inputs through the agent and save the replies. Nothing is graded here.

Usage: python3 evals/bench.py <skill> [input ...] [--model M] [--label NAME] [--file turn2.md] [--runs N]

Inputs are evals/<skill>/benchmark/<name>/input.md, or the file --file names in the same folder (turn2.md is
the input, a fixed first reply, and scripted answers). Each has a reference.md beside it, which the agent never
sees: the decisions the input leaves open, or the faults planted in its project. An input with a project/
folder beside it runs in a copy of that folder, set up as run.py sets up a fixture: committed on main, then
the input's branch/ folder committed on the branch feature-work, then its dirty/ folder left uncommitted.
Replies go to evals/<skill>/runs/bench-<label>/<name>.md, with the run's cost, model ID, and Claude Code
version in <name>.json and the transcript in <name>.jsonl. With --runs N each input runs N times, all at once,
and the replies are <name>-r1.md to <name>-r<N>.md: for a score that needs to know whether a reply repeats. See
evals/<skill>/benchmark/README.md for how the replies are scored.

An input's folder may hold a bench.json with any of these keys:

- "prompt": the prompt for this input, in place of the one in the skill's config.json.
- "project": another input's project folder to run in, with this input's own dirty/ folder over it.
- "keep": patterns of files the agent writes in its folder, such as a saved requirements file, which the reply
  does not hold. They are copied to <name>.files/ under their own paths.
- "timeout_seconds": the time limit for one run, in place of 600.
"""

import argparse
import json
import shutil
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import grading
import run


def keep(work, patterns, into):
    """Copy the files of the agent's folder that match an input's "keep" patterns, under their own paths."""
    shutil.rmtree(into, ignore_errors=True)
    for pattern in patterns:
        for path in sorted(p for p in work.glob(pattern) if p.is_file()):
            target = into / path.relative_to(work)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)


def one(skill, config, name, source, out, model):
    own = source.parent / "bench.json"
    own = json.loads(own.read_text()) if own.is_file() else {}
    prompt = own.get("prompt", config["prompt"]).replace("{input}", source.read_text())
    with tempfile.TemporaryDirectory(prefix=f"{skill}-bench-") as tmp:
        tmp = Path(tmp)
        (tmp / "work").mkdir()
        project = source.parent / own.get("project", "project")
        run.prepare_work(project if project.is_dir() else None, source.parent, tmp / "work")
        cmd = run.default_agent(config, run.build_plugin(skill, tmp / "plugin"), model) + [prompt]
        code, stdout, stderr = run.run_command(cmd, tmp / "work", own.get("timeout_seconds", run.DEFAULT_TIMEOUT))
        keep(tmp / "work", own.get("keep", []), out.with_suffix(".files"))
    if code != 0:
        out.with_suffix(".err").write_text(stderr or stdout)
        return f"FAIL  {name}: {run.agent_error(stdout, stderr)}"
    events = [json.loads(line) for line in stdout.splitlines() if line.strip().startswith("{")]
    trace = grading.summarize(events, config.get("watch", []))
    result = trace["result"]
    out.write_text(result.get("result", ""))
    out.with_suffix(".jsonl").write_text(stdout)
    stats = {k: v for k, v in result.items() if k != "result"}
    stats.update(model=trace["model"], claude_code_version=trace["cli_version"])
    out.with_suffix(".json").write_text(json.dumps(stats, indent=2))
    on = run.ran_on_text(trace["model"], trace["cli_version"])
    return f"ok    {name}: ${result.get('total_cost_usd', 0):.2f}{' (' + on + ')' if on else ''}"


def main(argv):
    parser = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1])
    parser.add_argument("skill")
    parser.add_argument("inputs", nargs="*")
    parser.add_argument("--model")
    parser.add_argument("--file", default="input.md")
    parser.add_argument("--label", default=time.strftime("%Y%m%d-%H%M%S"))
    parser.add_argument("--runs", type=int, default=1)
    args = parser.parse_args(argv)

    here = grading.EVALS / args.skill
    config = json.loads((here / "config.json").read_text())
    names = args.inputs or sorted(p.name for p in (here / "benchmark").iterdir() if (p / args.file).is_file())
    out_dir = here / "runs" / f"bench-{args.label}"
    out_dir.mkdir(parents=True, exist_ok=True)
    # One run keeps the plain name, so earlier records and scripts that read <name>.md still work.
    replies = [(n, f"{n}-r{i}" if args.runs > 1 else n) for n in names for i in range(1, args.runs + 1)]
    print(f"Started {len(replies)} runs. Replies go to {out_dir.relative_to(run.ROOT)}/")
    with ThreadPoolExecutor(max_workers=len(replies)) as pool:
        jobs = [pool.submit(one, args.skill, config, reply, here / "benchmark" / n / args.file,
                            out_dir / f"{reply}.md", args.model) for n, reply in replies]
        lines = [job.result() for job in jobs]
    print("\n".join(lines))
    return 1 if any(line.startswith("FAIL") for line in lines) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
