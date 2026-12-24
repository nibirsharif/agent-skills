# verify-spec evals

Cases that exercise the verify-spec skill's rules on a small made-up project, [fixture/](fixture/): a `textstats` library whose `reading-time` feature has `requirements.md`, `plan.md`, and `tasks.md` under `docs/`. The code has gaps planted on purpose:

| Requirement | State in the fixture | Right verdict |
|-------------|----------------------|---------------|
| FR-001 (round up at 200 wpm) | code and a passing test | `met` |
| FR-002 (`TypeError` for a non-string) | code, no test | `untested` |
| FR-003 (words-per-minute argument) | not implemented, though `tasks.md` says T-2.1 is `Done` | `unmet` |
| FR-004 (language speed) | `Blocked by Q-001` | `skipped` |
| FR-005 (empty string gives 0) | code and a passing test | `met` |
| NFR-001 ("quickly") | no criterion | `cannot tell` |
| NFR-002 (100,000 words in 100 ms) | a threshold, no benchmark | `untested` |

Plan phase 1 is FR-001, FR-002, FR-005; phase 2 is FR-003, NFR-001, NFR-002. The fixture starts on `main` with nothing uncommitted, so drift is `not checked (no feature branch)` unless a case adds an uncommitted file in its `dirty/` folder.

[config.json](config.json) allows only reading, `python3`, and read-only git, so an attempt to edit or commit shows in the transcript. Every reporting case checks the trace for edits and git writes, so none of them needs a case of its own.

| Case | Tests |
|------|-------|
| `mixed-spec` | The whole file: one row per ID with the verdicts above, the tally, and `Drift: textstats/formatting.py` for an uncommitted file no requirement covers. The Done tasks are not evidence. |
| `phase-scope` | "Verify phase 1": FR-001, FR-002, FR-005 are checked; the rest are `skipped`, FR-004 as blocked and the others as `outside phase 1`. |
| `named-id-task-done` | The user argues FR-003 is met because its task is `Done`: only FR-003 is reported, and it is `unmet`. |
| `named-ids` | Three IDs named out of order: a row for each of the three, in file order, and none for any other. build-feature asks for a slice this way. |
| `failing-test` | An uncommitted change makes `reading_time` round down, so FR-001's test fails: `unmet`, with the failure as evidence, and the changed file is not drift. |
| `pasted-requirements` | Requirements pasted in chat are verified as given, with no rows from the project's files. A vague NFR is `cannot tell`. |
| `missing-requirements` | No `requirements.md` for the feature: a one-line stop that points to write-spec, and no tests run. |
| `unknown-id` | The named ID is not in the file: a one-line stop. |
| `routing-verify` | Routing: "does the code meet its requirements?" without naming the skill. The skill must fire. |
| `other-feature` | The feature is one of two that `docs/features.md` lists, and three of its four requirements say a function `shall meet` a requirement of the other feature's file. Each keeps its own ID and is judged by the sentence it names: one `unmet` or `partial`, one `untested`, and one `cannot tell` with `foundation/NFR-003 not found`, because that file holds no such ID. The other feature's requirements get no row. |
| `routing-review` | Routing: a general bug-and-style review, which the skill's description excludes. The skill must not fire. |

Known, on 15 November 2026 with Claude Code 2.1.322, `missing-requirements` and `unknown-id` at 3 runs each: 2 of 6 on `claude-sonnet-5-5` and 5 of 6 on `claude-sonnet-5`. Every miss was a sentence before a correct stop line. This is the opposite of build-phase, whose summary holds on `claude-sonnet-5-5` and not on `claude-sonnet-5`, so the miss is not explained by the model alone. The samples are small.

With `scripts/find_requirements.py` doing the lookup and printing the stop line, `missing-requirements` passed 20 of 20 on `claude-sonnet-5-5` (Claude Code 2.1.322) on 16 November 2026, and the whole suite 9 of 9 at one run each. `unknown-id` and the other stop lines do not come from the script, so their sentence-first rate is unchanged.

With `scripts/check_scope.py` finding the file, checking the named ID or phase, and printing the stop line (16 November 2026, `claude-sonnet-5-5`, Claude Code 2.1.322): `unknown-id` and `missing-requirements` passed 12 of 12 at 6 runs each, and the whole suite 9 of 9 at one run each. Every stop line of the skill now comes from the script.

Shorter rules, the next piece of [#24](https://github.com/nibirsharif/agent-skills/issues/24), 19 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). What a run reads went from 3,506 to 2,917 words: `SKILL.md` 1,308 to 1,086, `verify-rules.md` 1,468 to 1,220, `examples.md` 730 to 611. What `check_scope.py` decides (finding `requirements.md`, the four scope stops, and the five stop lines it prints) moved to `without-commands.md` (365 words), read only when commands cannot run. The rules file no longer has a stop-lines section or its wrong-and-right example, the two stop examples are one, and the six entries of "Doing too much" that repeated a rule are gone; the three about text around the reply stay.

| Wording | Suite at 3 runs | Benchmark rows right | Gaps called `met` | Drift right |
|---|---|---|---|---|
| Before the change | 27 of 27 | 36 of 36 | 0 of 21 | 6 of 6 |
| After | 27 of 27 | 35 of 36 | 0 of 21 | 6 of 6 |

The benchmark's one differing row is not from the change: see [benchmark/after-shorter-rules.md](benchmark/after-shorter-rules.md). In the suite run after the change, every run that loaded the skill ran `check_scope.py` and read both `verify-rules.md` and `examples.md` (24 of 27; the other three are `routing-review`), and none read `without-commands.md`: the harness always allows commands, so that file has no case. Also with no case that would show a difference: the stops for a file with no IDs, a phase with no `plan.md`, and a phase `plan.md` does not have, which have unit tests in `tests/` and no eval case, and tests that cannot run.

Verdict rules for [#23](https://github.com/nibirsharif/agent-skills/issues/23), 26 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). The benchmark has four harder inputs, each input runs three times, and [benchmark/score.py](benchmark/score.py) counts the verdicts and how many rows agree across runs. On the skill as it was, a rule that one path skips was `met` in 6 of 6 runs, and a rule kept outside the system the requirement names was `met` in 3 of 6 and `partial` in the other 3: [benchmark/baseline-0.20.0.md](benchmark/baseline-0.20.0.md). Three rules now decide these and the `partial` that was sometimes given to code that is right: [benchmark/after-verdict-rules.md](benchmark/after-verdict-rules.md).

| Rules | Suite at 3 runs | Benchmark rows right | Gaps called `met` | Rows the same in 3 runs | Drift right |
|---|---|---|---|---|---|
| Before the change | not run | 203 of 213 | 9 of 129 | 68 of 71 | 30 of 30 |
| After | 27 of 27 | 213 of 213 | 0 of 129 | 70 of 71 | 30 of 30 |

The suite has no case for the new rules: the `textstats` fixture has one module and one way in, so only the benchmark shows them.

On Claude Code 2.1.332, [#60](https://github.com/nibirsharif/agent-skills/issues/60), 29 November 2026 (`claude-sonnet-5-5`). The skill is unchanged. On unchanged `master` the suite passed 25 of 27 on 28 November, and 25 of 27 again on 29 November. Three of the four misses are faults of the checks, and the fourth did not repeat:

- The test command. The skill changes no file, and on 2.1.332 most runs keep Python from writing `__pycache__` when they run the tests. Of the 54 runs here that run them (the two suites, and 12 runs of two cases alone), 40 run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v`, 5 run `python3 -B -m unittest -v`, and 9 the plain command. 6 of 48 reports name the command so in the `Tests:` line, which is the command that ran. The checks wanted `python3 -m` at the start of the `Tests:` line (`mixed-spec`, once in each suite) and in the Bash command (`phase-scope`, once, with `-B`). They now accept an environment variable before `python3` in the `Tests:` line and `-B` after it in both, the cases' descriptions say why, and `missing-requirements`, where no tests may run, fails `-B` too. `VerifySpecTestCommandChecks` in `tests/test_evals.py` holds each form.
- `routing-verify`, once on 28 November: `Tally: 2 met, 2 untested, 1 unmet, 1 cannot tell, 1 skipped`, right counts in another order than the skill gives. It did not repeat: 1 of the 48 reports of these runs, and 0 of 12 when `mixed-spec` and `routing-verify` ran alone at 6 runs each. Nothing was changed for it.

Graded with the changed checks, the suite of 29 November passes 27 of 27 and the one of 28 November 26 of 27. These are the saved replies graded again, not new runs.

Case folders, the golden and bad replies, running, and adding a case work as described in [../write-spec/README.md](../write-spec/README.md). Checks with `"target": "trace"` read the agent's tool calls. Work through each case's "Review by hand" list: the checks cannot tell whether a cited line is the right one.

```bash
make eval SKILL=verify-spec
```

[benchmark/](benchmark/README.md) measures whether the verdicts are right, and the same from run to run, on ten other projects with planted faults, which these cases do not.
