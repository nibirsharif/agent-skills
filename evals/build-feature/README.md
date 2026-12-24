# build-feature evals

Cases that run build-feature on a made-up `textstats` project in [fixture/](fixture/): a library with a command line, so the breaker has something to run, and a `reading-time` feature that has `requirements.md` and no plan or tasks. FR-001 to FR-004 can be built; FR-005 is blocked by Q-001.

[config.json](config.json) allows the Agent tool, file edits, git, and plain shell commands, since the subagents do the work under the same permissions. The prompt is the slash command, because build-feature is user-only. [hooks.py](hooks.py) checks that every reply is the script's summary or one of its questions, and nothing else.

| Case | Tests |
|------|-------|
| `whole-feature` | The whole loop on a real build: the four requirements that are not blocked are built, tried through the command, and judged by the real verify-spec. |
| `named-slice` | FR-001 and FR-002 are named: only those are built and verified, on a branch of their own, and the try really ran. |
| `rework-recovers` | Its `committed/` folder holds a project skill named `verify-spec`, a test double that reports a gap until a commit subject ends with `(rework)`. The gap goes to a new builder and the run ends `done`. |
| `round-limit` | `build_max_rework_rounds: 0` and a test double that always finds a gap: the run stops with the finding, and nothing is reworked. |
| `bad-verify-report` | A test double that says `met` with no evidence: rejected, asked for once more, then a stop. It never ends `done`. |
| `open-choice` | A requirement names a limit and gives no value. The builder stops with the question and picks no number. |
| `missing-requirements`, `blocked-id`, `dirty-tree` | Stops the script decides at the start: no subagent, no branch, no change. |
| `no-subagents` | The Agent tool is taken away: the run stops and does none of the work itself. |
| `routing-build-request` | Routing: a plain request to build one requirement. build-feature must not fire. |

What the cases do not prove:

- The three test doubles rely on a project skill named `verify-spec` being loaded for that bare name in place of the plugin's. A trace check fails the run when the real one loads.
- No case has the breaker find a real fault: a builder that writes the fixture's small feature correctly leaves nothing to find. What the script does with a `FAIL` line is unit-tested in [tests/test_drive.py](../../tests/test_drive.py), as are the branch rules, a changed spec file, a retry that drops a gap, and the question for more than 30 requirements.
- The fixture is tiny. How well the loop does on a real project is not measured here.

## Results

24 December 2026, `claude-sonnet-5-5` on Claude Code 2.1.332, 3 runs each with the judge: 33 of 33. Just before it, `no-subagents` and `open-choice` passed 12 of 12 at 6 runs each. A run of the whole loop took 62 to 105 seconds and cost $0.37 to $0.65 on this fixture.

What the runs before it changed:

- **The try that ran nothing.** In 1 of the first 5 full loops the breaker's shell commands were refused and it reported that nothing could be run, yet the run ended `done`. The rules now say to fall back to plain commands or a script file, and `drive.py` asks for such a try once more. If it still runs nothing, the summary says so.
- **A stop in other words.** 1 of 3 `open-choice` runs stopped without naming the requirement. `drive.py` now sends back a stop that is not in one of the forms builder.md gives, once.
- **A line on top of the summary.** The agent was told to write `Copying the summary.` before its last command, and in 1 of 33 runs that line opened the reply. Asking for both in one message made it worse: 5 of 45 replies opened with a line. Every such run had skipped the line before the command. Now `drive.py` prints `finish` with a neutral line to say and the command that shows the summary, and never shows the summary earlier: 0 of 45.
- **A dropped feature name.** 1 run of `open-choice` started the script without the name the user typed, and asked for it. SKILL.md now says that a lone word is the feature.
- **`git stash`.** 1 builder tried it, to see a test fail without its code. The rule now names that reason.
- **The fixture.** FR-002 and FR-004 did not say which error wins when the file is missing and the speed is wrong. 1 of 13 `whole-feature` runs stopped to ask, which is what the rules want, so FR-004 now decides it.

`bad-verify-report` failed once because the subagent loaded the plugin's verify-spec instead of the test double. build-phase's case of the same name has the same miss. It says nothing about the retry rule.

`run.py` starts every run of a call at once. Do not run two suites side by side: 66 runs together pushed a 16 GB machine into swap. Stopping half of them left a stale pyenv lock, which made `python3` hang and one batch void. About 12 at a time is safe there: name four cases per call.
