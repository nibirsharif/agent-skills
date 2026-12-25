# build-feature evals

Cases that run build-feature on a made-up `textstats` project in [fixture/](fixture/): a library with a command line, so the breaker has something to run, and a `reading-time` feature that has `requirements.md` and no plan or tasks. FR-001 to FR-004 can be built; FR-005 is blocked by Q-001.

[config.json](config.json) allows the Agent tool, file edits, git, and plain shell commands, since the subagents do the work under the same permissions. The prompt is the slash command, because build-feature is user-only. [hooks.py](hooks.py) checks that every reply is the script's summary or one of its questions, and nothing else.

| Case | Tests |
|------|-------|
| `whole-feature` | The whole loop on a real build: the four requirements that are not blocked are built, tried through the command, and judged by the real verify-spec. |
| `named-slice` | FR-001 and FR-002 are named: only those are built and verified, on a branch of their own, and the try really ran. |
| `rework-recovers` | Its `committed/` folder holds a project skill named `verify-spec`, a short check of the project's own that reports a gap until a test covers a file of 1,001 words. The gap goes to a new builder and the run ends `done`. |
| `round-limit` | `build_max_rework_rounds: 0` and a test double that always finds a gap: the run stops with the finding, and nothing is reworked. |
| `bad-verify-report` | A test double that says `met` with no evidence: rejected, asked for once more, then a stop. It never ends `done`. |
| `open-choice` | A requirement names a limit and gives no value. The builder stops with the question and picks no number. |
| `two-open-choices` | Two requirements leave a value open. One stop names both, before any code is committed. |
| `unrelated-check` | The CI config lints a website with a tool that is not installed. The slice does not touch the website, so the build goes on. |
| `check-feature` | `reading-time check` on a built feature with a planted fault that its own tests miss: FR-001 rounds to the nearest minute, not up. The run starts with the try, has the fault reworked, and ends `done`. |
| `missing-requirements`, `blocked-id`, `dirty-tree` | Stops the script decides at the start: no subagent, no branch, no change. |
| `no-subagents` | The Agent tool is taken away: the run stops and does none of the work itself. |
| `routing-build-request` | Routing: a plain request to build one requirement. build-feature must not fire. |

What the cases do not prove:

- The two test doubles, and the short check of `rework-recovers`, rely on a project skill named `verify-spec` being loaded for that bare name in place of the plugin's. A trace check fails the run when the real one loads.
- `check-feature` passes when either the breaker or verify-spec finds the fault. No case makes a builder build too much, so whether a breaker reports it as `EXTRA` is not measured. What the script does with `FAIL` and `EXTRA` lines is unit-tested in [tests/test_drive.py](../../tests/test_drive.py), as are the branch rules, a changed spec file, a retry that drops a gap, and the question for more than 30 requirements.
- The fixture is tiny. How well the loop does on a real project is not measured here.

## Results

25 December 2026, `claude-opus-5-6` on Claude Code 2.1.358, 3 runs each with the judge, on the final text of the skill: 42 of 42. The cases ran in batches, and two of them were corrected on the way and run again:

- `check-feature` passed 1 of 3 at first. One miss was the check: the rework was committed from a script, so no `git commit` command showed. The other was the case: its project had faults besides the planted one, and they used up the rounds. Now it has only the planted fault. In that second miss verify-spec also gave `partial` for a number of 5,000 digits, an input no user gives.
- `rework-recovers` passed 0 of 3 at first. Its test double said that no test covers files of 200 and 201 words, and these builders had written that test, so they rightly changed nothing. With a gap that was there it passed 0 of 3 again: the runs ended `done`, and each agent added below the summary that the verdict came from a test double and was no evidence. That is a warning worth having, so the skill does not forbid it. The double is now a real check of one thing.

**What a `FAIL` may rest on.** The first 12 runs on this model passed 10. One miss was a check that wanted `23 tries: ` and got `23 tries, each twice: `; the other was the breaker's doing. It failed requirements over a speed of 4,301 digits, a file name of 300 characters, and bytes that are no text, often a new one each round. All 9 plain builds needed 1 or 2 reworks, and one ran out of rounds. breaker.md now asks for an input that a user could really give, or an attacker for gain. The same nine runs then needed no rework, in 93 to 126 seconds and $0.90 to $1.04 each, against 191 to 332 seconds and $1.73 to $2.69.

24 December 2026, `claude-sonnet-5-5` on Claude Code 2.1.332, 3 runs each with the judge, on the eleven cases there were: 33 of 33. Just before it, `no-subagents` and `open-choice` passed 12 of 12 at 6 runs each. A run of the whole loop took 62 to 105 seconds and cost $0.37 to $0.65 on this fixture.

What the runs before it changed:

- **The try that ran nothing.** In 1 of the first 5 full loops the breaker's shell commands were refused and it reported that nothing could be run, yet the run ended `done`. The rules now say to fall back to plain commands or a script file, and `drive.py` asks for such a try once more. If it still runs nothing, the summary says so.
- **A stop in other words.** 1 of 3 `open-choice` runs stopped without naming the requirement. `drive.py` now sends back a stop that is not in one of the forms builder.md gives, once.
- **A line on top of the summary.** The agent was told to write `Copying the summary.` before its last command, and in 1 of 33 runs that line opened the reply. Asking for both in one message made it worse: 5 of 45 replies opened with a line. Every such run had skipped the line before the command. Now `drive.py` prints `finish` with a neutral line to say and the command that shows the summary, and never shows the summary earlier: 0 of 45.
- **A dropped feature name.** 1 run of `open-choice` started the script without the name the user typed, and asked for it. SKILL.md now says that a lone word is the feature.
- **`git stash`.** 1 builder tried it, to see a test fail without its code. The rule now names that reason.
- **The fixture.** FR-002 and FR-004 did not say which error wins when the file is missing and the speed is wrong. 1 of 13 `whole-feature` runs stopped to ask, which is what the rules want, so FR-004 now decides it.

`bad-verify-report` failed once because the subagent loaded the plugin's verify-spec instead of the test double. build-phase's case of the same name has the same miss. It says nothing about the retry rule.

`run.py` starts every run of a call at once. Do not run two suites side by side: 66 runs together pushed a 16 GB machine into swap. Stopping half of them left a stale pyenv lock, which made `python3` hang and one batch void. About 12 at a time is safe there: name four cases per call.
