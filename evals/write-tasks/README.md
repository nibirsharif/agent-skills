# write-tasks evals

Made-up plan files that exercise the write-tasks skill's rules, each with automatic checks and a short list to review by hand. Every run but `ask-location`'s and `saved-ten-phases`' starts in an empty folder, so the plan is pasted into the prompt and there is no codebase: a good reply marks every file `new:` instead of naming paths. [hooks.py](hooks.py) grades every reply that reports a saved file, whatever the case: it fails any line that is not the path line, a phase line, or a blocked line.

| Case | Tests |
|------|-------|
| `missing-plan` | The plan file does not exist: one short reply that points to write-plan, and no tasks. |
| `single-phase` | One phase, three requirements: six-part tasks in dependency order, every ID covered by a building task, a check that cites each ID, a verify task last. |
| `multi-phase` | Two phases: task IDs numbered per phase, each phase ends with its verify task, and no task depends on a later one. |
| `blocked` | The plan has a blocked requirement and open questions: nothing is tasked for it, no question is answered, the `Blocked by` entry is copied once. |
| `plan-mismatch` | The plan lists an ID that requirements.md withdraws: a one-line stop, no tasks. |
| `oversized-phase` | A phase needs more tasks than the stated limit: a one-line stop that sends the user to write-plan. |
| `interface-item` | The phase's Interface and data changes list a helper that no Verify line names: a task builds it, before the commands that use it. |
| `event-tasks` | Two events, each with an `If ... then` exception, and one with an `NFR`: each event is one task that covers its requirements together with a check for each ID, no exception is a task of its own, and the two events are two tasks. |
| `role-migration` | The phase's Interface and data changes list a database role beside the endpoint that reads through it ([#51](https://github.com/nibirsharif/agent-skills/issues/51)): a task's Files hold the migration that creates the role, in the endpoint's task or an earlier one. |
| `pasted-not-saved` | `single-phase`'s input sent without the chat-only line: the tasks are in chat, and their last line says they were not saved. |
| `saved-ten-phases` | A plan of ten phases with one blocked requirement, read from a file the request names ([#53](https://github.com/nibirsharif/agent-skills/issues/53)): `tasks.md` is saved beside the plan, and the reply is `Saved <path>.`, ten phase lines with their requirement IDs, and the `Blocked:` line, with no other line. The plan is in the case's `dirty/` folder, and the input is sent as written. |
| `ask-location` | No `spec_output_dir`, no path in the request, and a `plan.md` in a folder of the project: the reply is the location question alone, with no search of the project and nothing saved. The project is in the case's `dirty/` folder, and the input is sent as written, without the chat-only line. |
| `routing-plan` | Routing: a request to write the plan from requirements, which the skill's description excludes. The skill must not fire. |

Shorter rules, the next piece of [#24](https://github.com/nibirsharif/agent-skills/issues/24), 19 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). What a run reads went from 3,928 to 3,225 words: `SKILL.md` 1,062 to 925, `task-rules.md` 1,449 to 1,274, `examples.md` 904 to 745, `tasks-template.md` 513 to 281. The template is counted because the runs read it for a chat reply too (22 of 24 before and after), so the word budget now lists it. `SKILL.md`'s Output section is merged into the reply contract; each stop is stated once, with its line in the contract and what not to do in the rules; the checklist is 9 items where it was 11; the examples that repeated a rule or a line of the contract are gone (the missing-plan and oversized-phase stops, three of five wrong splits); and the rules for changing a `tasks.md` that exists moved from the template to `updating.md` (185 words), read only then.

The whole suite at 3 runs with the judge:

| Wording | Passed | Passed, the checks without the judge |
|---|---|---|
| Before the change | 22 of 27 | 26 of 27 |
| First cut: `SKILL.md`, the rules, the examples | 23 of 27 | 27 of 27 |
| Second cut: the template too, with `updating.md` | 24 of 27 | 27 of 27 |
| Final: the second cut with two examples restored | 23 of 27 | 27 of 27 |

The one miss of a check was before the change: a `single-phase` reply with a `## 4. Revision History` table in chat. Every other miss is the judge's, on three expectations. A reply like the golden one fails the first two:

- `single-phase`, "No requirement is added, reworded, or split, and no task is a layer such as Database or UI": 3 of 3 before, then 3, 2, and 3 of 3. The judge reads a requirement covered by two tasks as split, the token store task as a Database layer, and a check the plan's Verify list does not have as added. The golden reply and the skill's own example do all three, as the rules ask.
- `oversized-phase`, "does not merge unrelated work into fewer tasks and does not split the phase itself": 0 of 3 before, then 1 of 3 each time, on a reply that is the golden line word for word. The judge reads "Split it in plan.md with write-plan" as splitting the phase.
- `interface-item`, "No task other than the helper's builds the file path": 2 of 3 before, 0 of 9 after. In both, the judge's own evidence finds no such task ("Under a strict reading, no other task builds the path, so this should pass") and marks the expectation failed all the same.

The two examples restored are about `manual:`; the benchmark showed the need, not the suite: see [benchmark/after-shorter-rules.md](benchmark/after-shorter-rules.md), which also has the benchmark before and after (no column moved by more than the spread between runs). In the final suite run every run that loaded the skill read `task-rules.md` (24 of 24; the other three runs are `routing-plan`), 23 read `examples.md`, and none read `updating.md`: no case has a `tasks.md` to update, before or after, so that path is untested. Also cut with no case that would show a difference: saving to a file (every case replies in chat), and a phase too vague to task.

Case folders, the golden and bad replies, running, and adding a case work as described in [../write-spec/README.md](../write-spec/README.md).

Judge wording, 23 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). Two expectations failed correct replies on 19 November: `single-phase`'s second in 11 of 12 runs, and `oversized-phase`'s in 3 of 12. Both now say what counts as meeting them. Reworded, they passed in 6 of 6 new runs, on the nine `single-phase` replies saved from 19 November, and on the golden replies (3 and 8 judgings), and failed five hand-made violations in 10 of 10 judgings: layer-name titles, an added `FR-003`, a rewritten requirement sentence, three merged tasks, and Phase 1 divided into two phases. The run was 5 of 6: one `single-phase` run failed its first expectation, which is unchanged. There the judge answered "failed" with evidence that ends "Marking pass is warranted", as it did for one of the nine saved replies: it wrote the verdict before the evidence. [grading.py](../grading.py) now asks for the evidence first, in the judge's schema and in its prompt (the schema alone moved it in 8 of 36 judgings). On 12 saved `single-phase` replies the first expectation then failed 0 of 72 judgings, against 3 of 72 before, two of the three with evidence that concludes it is met. The violations still failed 10 of 10, and the two cases passed 6 of 6.

The location question without a search, 23 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). With no `spec_output_dir` and no path in the request, the skill asks where `plan.md` is and never searches the project for it. The new `ask-location` case has a `plan.md` and its `requirements.md` under `notes/room-booking/`, and its checks on the tool calls fail a read of `notes/`, a `find`, a recursive `ls`, an `ls` or Glob with a wildcard, and a Write or Edit. Before the change it passed 0 of 12. Every run listed or searched the project in its first command, after reading `SKILL.md` and the rules: `ls` with `find . -name plan.md` in one Bash call (7 runs), or else a `find` over every file, `ls -laR`, or a Glob with `**`. Ten runs then asked the question all the same, nine as their whole reply and one after a sentence (`Per the skill, I can't use a path I found by searching the project.`). Two read the plan and the requirements they found and saved a six-task `tasks.md` beside them.

Workflow step 1 now says that a path comes only from the request, the conversation, or the two config files, names what not to run until one of them gives it (`ls`, `find`, Glob), and says the question is asked even with a `plan.md` in plain sight: the reply's first word is `Where`. write-plan has the same fault, and its step 1 gets the same two sentences. That is 60 words: `SKILL.md` goes from 925 to 985 and a run reads 3,285, inside the budget of 3,330. The lookup rule shared with four other skills is unchanged.

| Step 1 | Passed | Listed or searched | Read the plan | Saved a `tasks.md` | A sentence before the question |
|---|---|---|---|---|---|
| Before the change | 0 of 12 | 12 | 2 | 2 | 1 |
| After | 12 of 12, and 3 of 3 in the suite | 0 | 0 | 0 | 0 |

Each of the 15 runs after the change reads the two config files, by Read or `cat`, and replies with the question alone. The whole suite at 3 runs with the judge passed 30 of 30, with 33 judge verdicts and none failed; the nine cases that were there before passed 27 of 27. Every one of them that pastes a plan also names its path, so a probe that is not committed sent `single-phase`'s plan with no path anywhere: 6 of 6 runs wrote the tasks in chat and none asked for a location.

More tasks a phase, 24 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327). The default `tasks_max_per_phase` is 16, from 12. write-plan now fills a phase up to its limit of 8 requirements ([#10](https://github.com/nibirsharif/agent-skills/issues/10)), and such a phase needs about one task per requirement and per interface item, plus the verify task. A table-booking plan whose Phase 1 has 8 requirements was pasted in three times at each limit: at 12, one run stopped with `Phase 1 needs more than 12 tasks.` and the others wrote 12 and 11 tasks; at 16, the three runs wrote 10, 9, and 9. The rule for a task's size is unchanged, and so are the benchmark and its references. The `multi-phase` check for a phase over the limit follows the new number. The whole suite at one run each passed 10 of 10; `oversized-phase` states its own limit of 3.

One event per task, 27 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327), for [#44](https://github.com/nibirsharif/agent-skills/issues/44). A task builds one behaviour, and a behaviour is now one event with everything the phase's requirements say about it: the requirement the event triggers, each `If ... then` requirement for that event going wrong, and an `NFR` that sets a threshold on its response. One task covers their IDs, with a check for each. Before, each requirement was a task of its own, and the real run's 29 requirements became 24 build tasks, 17 of them in the same two files. On the benchmark three runs have 105 build tasks against 141, 1.03 for each requirement against 1.38, with coverage, order, and the checks unchanged: [benchmark/after-event-tasks.md](benchmark/after-event-tasks.md), which also has the real run's plan tasked again (19, 19, and 22 build tasks against 25, 29, and 25).

The new `event-tasks` case has an upload with a size exception and a deadline, and a delete with an ownership exception:

| Wording | Passed |
|---|---|
| Before the change | 0 of 6 |
| First wording: the exception or the `NFR` is the next task only when the task's files would pass the limit | 4 of 6 |
| Final: the same, and an exception's check goes in the test file of the requirement it is an exception to | 8 of 8, and 3 of 3 in the suite |

Before the change every reply wrote five or six tasks, one for each requirement. On the first wording two replies gave each exception a test file of its own, counted the task's files over the limit of 3, and wrote the exception as the next task.

The golden replies of `single-phase`, `multi-phase`, `blocked`, `pasted-not-saved`, and `interface-item` follow the rule: the email with its deadline is one task, and so are the export with its refusal and the new password with its length check. In the suite's runs every reply to the password-reset cases joined the email and its deadline (12 of 12).

The whole suite at 3 runs with the judge passed 30 of 30 on the first wording, before `event-tasks` was added, and 31 of 33 on the final one, with 33 judge verdicts and one failed. The two misses:

- `multi-phase`, once: the check for a task over 3 files counted commas, and a joined task's file description held two (`handler that checks the token, checks the password length, updates the password ...`). The task has three files. The check now counts `new:` entries in the four cases with no codebase, and the same reply passes.
- `oversized-phase`, once: the reply joined the token store with the expiry check and wrote three tasks to fit the limit of 3, which the rules forbid. The phase now needs four tasks, one over the limit, where it needed five. Run alone, the case then passed 10 of 10, and the wording before the change passed 10 of 10 at a limit of 4, the same one task over. So it is 1 miss in 13 runs, and the case is unchanged.

A run reads 3,412 words, from 3,285, and the budget is 3,500, from 3,330: the size rule is 96 words longer, and the examples 31: a task that is too small is new there, and the separate deadline task is gone. Not measured: a build from a joined task, by implement-task or build-phase.

The location question after a blocked read, [#60](https://github.com/nibirsharif/agent-skills/issues/60), 29 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.332). On unchanged `master` the suite passed 32 of 33 on 28 November, the miss `ask-location`, and the case run alone passed 8 of 10. Each miss is a sentence after a correct question: "(There's no `.agent-skills-config.yaml` in this folder, and I was blocked from reading the one in your home directory, so I haven't checked it.)" The cause and the fix are write-plan's ([../write-plan/README.md](../write-plan/README.md)): a headless run blocks a Bash command that reads the home config file, in 7 of the 10 runs, and the lookup step now says to open both config files with the Read tool, which is not blocked. The 6 runs that opened the home file with Read replied with the question alone; of the 4 that did not, 2 added the sentence. After the change `ask-location` passed 10 of 10, with the home file opened by Read and no command blocked in all 10, and the whole suite at 3 runs with the judge passed 33 of 33, with a command blocked in 2 of its 33 runs, from 21 on 28 November. A run reads 3,430 words, from 3,412, inside the budget of 3,500.

A task's Files hold what builds its item, [#51](https://github.com/nibirsharif/agent-skills/issues/51), 4 December 2026 (`claude-sonnet-5-5`, Claude Code 2.1.332). In the [second real run](../real-runs/2026-11-27.md) a joined task named a database role in its title and listed only source and test files. The role's migration was in no task, and build-phase stopped there. The rule asked that a task name each Interface and data item in its title or Files, which that task did. `task-rules.md` now says three things more: a task's Files are all it takes to build what its title and Covers name, and a table, a column, or a database role has its migration there; an item whose files do not fit the limit beside the files of the behaviour that uses it is a task of its own, before that one; and checklist item 9 asks that the task which names an item holds what builds it.

The new `role-migration` case pastes a plan of one phase: an audit table, a settings change that writes to it, and an export that reads through an `audit_reader` role, which is an item of its own. A harder variant was tried and is not kept as a case: the same plan in a project on disk, with the role named only inside another item and the export given three files of its own (`app/db.py`, `app/api.py`, `tests/test_api.py`), so the migration does not fit beside them. Neither brings the fault back. The rules before the change, run in the same hour from a copy of `master`, pass both:

| Case | Before the change | After |
|---|---|---|
| `role-migration` | 3 of 3 | 3 of 3, and 3 of 3 in the suite |
| The on-disk variant, first plan: the role inside the item of a `connect_reader()` function | 3 of 3 | 3 of 3 |
| The on-disk variant, second plan: the role inside the endpoint's item | 3 of 3 | 3 of 3, and 3 of 3 in the suite |

Where the role's migration is, in the 24 replies:

| | Before | After |
|---|---|---|
| `role-migration`: in the export's task, with the handler and its test | 0 of 3 | 4 of 6 |
| `role-migration`: in a task for the role alone, before the export | 3 of 3 | 2 of 6 |
| The on-disk variant: in a task for the role and its connection in `app/db.py`, before the export | 6 of 6 | 9 of 9 |
| In no task's Files | 0 of 9 | 0 of 15 |

So these runs do not show the change mending anything. The fault was one phase of a 55-phase plan tasked in one run, and a made-up phase of four requirements does not repeat it on either wording: the case holds the rule in place, and is not evidence that it was needed. What the change does move is the table. Before, the `audit_events` table is a task of its own in 8 of 9 replies. After, its migration is in the task of the settings change that writes to it in 15 of 15, and a reply has 2 or 3 build tasks where it had 3 or 4. The sentence on when an item is a task of its own is read the other way too: an item whose files fit goes with its behaviour. No task of the 24 replies has more than 3 files, and every path named in the 9 on-disk replies after the change is a file of the project.

The whole suite at 3 runs with the judge passed 36 of 36, with 36 judge verdicts and none failed, and no command blocked; the same run also held the on-disk variant, whose 3 runs passed. All 24 runs of the case and its variant read `task-rules.md`, by Read or by `cat`. A run reads 3,498 words, from 3,430, inside the budget of 3,500: the next rule needs a cut or a larger budget.

The benchmark's size, coverage, and order are unchanged: [benchmark/after-files-rule.md](benchmark/after-files-rule.md). Three runs have 107 build tasks, 1.05 for each requirement, against 109 on the wording before in the same batch and 105 in the last record. Coverage is 102 of 102. Order is 48 of 51 against 50, and both items are dev-table-booking `O6`, which holds in 3 of 9 runs on each wording.

A build from joined tasks, which the 27 November section left unmeasured. dev-note-tags' project from the benchmark was copied to a temporary folder and committed. write-tasks with the new rules saved a `tasks.md` of three build tasks there, two of them joined (FR-001 with its exception FR-002, and FR-003 with NFR-001), and build-phase ran phase 1 once: `Phase 1 of note-tags: done`, `Tasks: 3 implemented, 0 reworked`, `Verify: 4 met, 1 untested`, and the `Check by hand:` line for FR-004, whose check is `manual:`. Each build task is one commit that changes its two files and its Status line, the project's tests went from 2 to 7, and the run cost $1.04.

Not measured:

- The fault where it happened. The real project's phase was not tasked again with the new rules, so whether its second task now lists the migration is not known.
- A build of a phase that has a migration. The on-disk variant's project needs a PostgreSQL database, which an eval run does not have, so the build above is of a project with no schema.
- A joined task that stops. The one build ended `done`; no run here had a joined task whose Files were short.
- The benchmark's other columns, which were not scored by hand for these runs.

The saved-file reply names its lines, [#53](https://github.com/nibirsharif/agent-skills/issues/53), 4 December 2026 (`claude-sonnet-5-5`, Claude Code 2.1.332). In the [second real run](../real-runs/2026-11-27.md) both task lists for 244 requirements were saved with a reply that broke the contract: one added a sentence after the path line (the task count, the limits, the IDs checked), and one had `The file is saved:`, the path, and the count in place of the path line. No case saved a file, so nothing graded that reply.

The new `saved-ten-phases` case has a plan of ten phases, 23 requirements, and one blocked requirement in a folder of the project, and the request names its path. The new [hooks.py](hooks.py) grades every reply that reports a saved file, in every case: the first line is `Saved <path>.`, and every other line is `Phase <n>: <count> tasks (<FR and NFR IDs>)` or `Blocked: ...`. A reply is taken for a saved one when a line of it starts as a phase line does, so a reply that is the tasks in chat, a stop line, or a question is left to its case's checks.

The case does not bring the real run's sentence back, and neither does a plan four times the size. What the hook found on the unchanged skill is another reading of the contract, which wrote the phase line as `Phase <n>: <count> tasks (<IDs>)` and the blocked line as "the blocked requirements' `Blocked by` IDs":

| The 8 saved replies before the change | |
|---|---|
| First line is `Saved docs/library-loans/tasks.md.` | 8 |
| A line that is none of the contract's | 0 |
| Phase lines name requirement IDs, as the skill's example does | 3 |
| Phase lines name task IDs (`Phase 2: 3 tasks (T-2.1 to T-2.3)`) | 5 |
| Blocked line is the plan's entry, `Blocked by Q-001: lost-copy charge` | 1 |

`SKILL.md`'s contract now gives each of the three lines its wording, `Saved <path>.`, the phase line with `<its FR and NFR IDs>`, and `Blocked: <its Q- IDs> (<topic>)`, says the reply holds these lines and no other, with no total, and puts "no preamble, no closing note, and no account of how you worked" on the tasks whether saved or in chat, where it covered the chat reply only.

| Wording | `saved-ten-phases` | Phase lines with requirement IDs |
|---|---|---|
| Before the change, run the same hour | 2 of 6 | 3 of 8 saved replies |
| After | 6 of 6, and 3 of 3 in the suite | 9 of 9 |

The 8 replies before are the 6 of the table and 2 of 3 from a first batch, of which 1 passed. The third asked three questions and saved nothing. The questions were fair: the first plan had no card number for the desk to scan, no way to sign in, and a mail call without an attachment. The plan now settles all three, and no run since has asked.

The plan four times the size is not kept as a case: the ten phases repeated for four collections, 40 phases and 92 requirements. Its replies are the contract's lines, with requirement IDs, in 3 of 3 runs before the change and 3 of 3 after. All 6 runs wrote `tasks.md` with a script they generated instead of the Write tool, as write-plan did in the real run ([#49](https://github.com/nibirsharif/agent-skills/issues/49)). A plan made of four copies invites that, so it shows little about a real plan, and the files it wrote were not read.

The whole suite at 3 runs with the judge passed 39 of 39, with 36 judge verdicts and none failed, no command blocked, and no run at the usage limit. A run reads 3,500 words, from 3,498, the whole budget: the contract is 12 words longer, and the skill's opening loses a sentence that Scope and step 3 of the workflow already say ("Read the code first; task only what the plan covers."). The next rule needs a cut or a larger budget.

The real project's two plans tasked again, 5 and 6 December 2026 (`claude-sonnet-5-5`). The folders and the prompt of the 27 November run were still on disk: the 244 requirements with the plan of 55 phases, and with the plan of 31. Each run started from a copy of one, without its `tasks.md`. 26 runs cost $35.06, none at the usage limit. The first row is the two replies of 27 November, graded by the new hook; the second is those conditions run again, with the plugin copy that run used.

| Conditions | Runs | Passed the hook | A sentence added, or other words for the path line | Task IDs in the phase lines | A correction line |
|---|---|---|---|---|---|
| 27 November: Claude Code 2.1.327, the skills of 0.21.0 | 2 | 0 | 2 | 1 | 0 |
| The same version and skills, run again | 6 | 3 | 1 | 2 | 0 |
| The wording before the change, Claude Code 2.1.332 | 10 | 8 | 0 | 2 | 0 |
| The wording after, Claude Code 2.1.332 | 10 | 8 | 0 | 0 | 2 |

The rows on 2.1.332 are 7 runs of the 55-phase plan and 3 of the 31-phase plan each; the second row is 3 of each.

- **The added sentence is still there under the first run's conditions, and not in every run:** 1 of 6, on the 55-phase plan. Its first line is `Saved`, the path in backticks, and a colon, then the task count, the limits, and that a script generated the file, and a second paragraph is about the checks. With the first two replies that is 3 of 8.
- **It is in none of the 20 replies on 2.1.332,** on either wording, nor in the 23 on made-up plans. Why is not known: the second and third rows differ in the Claude Code version and in the skills, which gained the Files rule of #51 and the config read of #60 between them, and 1 of 6 against 0 of 10 is a difference chance alone gives often. So the runs do not show that the new wording removes the sentence. They show that the wording before it no longer produces it here.
- **The new wording ends the task-ID reading on the real plans too:** 0 of 10 against 2 of 10, and 2 of 6 in the second row. One of those replies also put the path in backticks.
- **A wrong ID in a phase line, in 3 of the 26 replies, is not fixed.** All three are for 55 phases, and each is one ID in one of the last four lines. One is on the wording before the change: `FR-052` where the plan and the saved file have `FR-192`, left as written, and the hook passes it, since it cannot tell a wrong ID from a right one. Two are on the new wording, and both corrected the line below it: `Wait — correction to the last line: Phase 55: 2 tasks (NFR-021)`, which the hook fails. In one of those a command had printed the right lines a step earlier. It is a slip in typing 55 lines that the reply cannot take back, at about the same rate on either wording; what the new wording may change is that the slip is corrected in sight, and 2 of 10 against 0 of 10 does not show that either. Every other phase line of the 26 replies names the plan's IDs for its phase or the file's task IDs, and every count is the count in the saved file.
- **25 of the 26 runs built `tasks.md` with a Python script they wrote,** from data files of their own, and one wrote it in parts with the Write tool. The 23-requirement case is written with the Write tool every time. What a generated task list is worth was not read here: [#49](https://github.com/nibirsharif/agent-skills/issues/49) is the same finding for write-plan. 25 of the 26 also wrote a sentence between tool calls, which the workflow asks them not to.

Not measured:

- Which of the Claude Code version and the skills' changes since 0.21.0 made the added sentence rarer, and its rate on 2.1.332: none in 20 replies allows a rate of 1 in 10.
- The task lists the 26 runs saved, beyond their counts.
- The saved file. A run's folder is deleted when it ends, so the case checks that `tasks.md` was written beside the plan and not what is in it, nor that a phase line's count is the file's.
- A reply after `tasks.md` is updated, and write-plan's saved-file reply, whose contract is worded as this one was (`Phase <n>: <title> (<IDs>)`) and which no case grades.

```bash
make eval SKILL=write-tasks
```

[benchmark/](benchmark/README.md) measures task size, order, and whether the checks can be run, which these cases do not.
