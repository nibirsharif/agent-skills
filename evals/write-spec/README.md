# write-spec evals

Made-up inputs that exercise the write-spec skill's rules, each with automatic checks and a short list to review by hand. No real product document is used here.

| Case | Tests |
|------|-------|
| `prd-solar-monitoring` | A 40-statement PRD full of traps: misuse written with When, a runtime setting written with Where, a response that needs judgement, `or` between responses, a contradiction, a statement with no system, an `only` that must stay a prohibition, a schedule, an implementation choice, business decisions, open limits, a time with no time zone, project dates. Also batching: more than 10 gaps. |
| `clean-feature` | A complete input: everything is written, and at most the coverage-gap question is asked. |
| `nfr-ids` | Functional and non-functional requirements take separate `FR` and `NFR` sequences, and a deadline on a behaviour is split into an `FR` and an `NFR`. |
| `followup-answers` | A follow-up turn: three of six questions are answered and a deadline is added. New requirements are marked `(new)` and continue the sequences, the unchanged requirement is not repeated, answered questions are not asked again, and unanswered ones keep their IDs. |
| `followup-first-requirements` | A follow-up turn after a first reply of questions only: the first requirements are still marked `(new)`, start at `FR-001`, and new questions continue after the highest `Q` ID. |
| `propose-system` | The input names no system and the project's README names one: the question carries it as `Proposed:`, the statement is shown as a draft without that name, and no requirement is written before the user confirms. The project is in the case's `dirty/` folder. |
| `code-facts` | The project holds the named system's code, and two facts in it would change a requirement: a rule the input does not mention that stops a response, and a value the input says is today's where the code has another. Each gets a question that names its file, the contradicted statement is not written, the other three are, and no requirement comes from the code ([#22](https://github.com/nibirsharif/agent-skills/issues/22)). |
| `code-no-facts` | The same project where the code differs from the input only in what the input changes (a status code, a return value): both statements are written and no question is asked because of the code. |
| `draft-slots` | One statement is complete, one lacks only a time zone, one lacks only its system, and one gives only an impression: the first is written, the next two are drafts with the question's ID where the missing part goes, and the impression gets questions and no draft ([#21](https://github.com/nibirsharif/agent-skills/issues/21)). |
| `vague-only` | Only impressions and no system: questions only, and no draft. |
| `assume-defaults` | The user asks for defaults: no value is assumed, and business decisions get no proposal. |
| `ask-location` | No path in the request, no `spec_output_dir` (the input is sent as written, not through the chat-only prompt): the reply is the one location question and no requirement. |
| `spec-dir` | The same request where the project's config sets `spec_output_dir`: the skill's `target.py` gives the folder, the file is saved at `docs/password-reset/requirements.md`, the reply's last line is ``Saved to `docs/password-reset/requirements.md`.``, and the location question is not asked ([#42](https://github.com/nibirsharif/agent-skills/issues/42)). The config is in the case's `dirty/` folder. |
| `labelled-rows` | The input is a document in the project with five labelled rows: two complete, one that names the whole area those two give, one that names a feature in three words, and one of a later release. The two are written, the feature gets a question and no requirement, the skill's `trace.py` is run on the document and the saved file, and the file names all five labels ([#48](https://github.com/nibirsharif/agent-skills/issues/48)). The document and the config are in the case's `dirty/` folder. It is also the case for an input under the limit of 20 statements: no split is proposed and no `features.md` is saved. The limit itself, 20 as one spec and 21 as a split, is checked by the unit tests of `split.py`, which cost nothing. |
| `split-proposal` | A product document with 31 labelled rows, over the 20 one spec takes. The reply is the split proposal and nothing else: at least two features with their rows, one `In no feature:` line, and the question, with no requirement and no saved file. [hooks.py](hooks.py) runs the skill's `split.py` on the reply against the case's document, so every label must be in exactly one feature or in the list that fits none. |
| `split-first-feature` | The turn after the proposal: the user accepts the split and names the feature to write first. The list is saved as `docs/features.md` in the proposal's lines, then the feature's ten rows are written and saved; no other feature's row gets a requirement or a question, no other feature's file is written, and the lines carry no follow-up marker. |
| `split-next-feature` | A saved `features.md` and the foundation's `requirements.md` are in the project, and the request asks for a feature by name. Its rows are read through `split.py`, written to its own folder, and where it adds a page or a change that a foundation requirement holds for, one requirement says `shall meet foundation/<ID>` and repeats nothing. |
| `routing-gherkin` | Routing: a Given/When/Then request, which the skill's description excludes. The skill must not fire. |

Each case folder holds:

- `input.md`: the input. The runner wraps it in the prompt from [config.json](config.json), which names the skill, except in routing cases, which are sent as written.
- `checks.json`: the checks, in the format described in [evals/grading.py](../grading.py): line counts, patterns that must and must not appear, whether the skill must fire, expectations for the LLM judge, and a checklist to review by hand.
- `golden.md`: a hand-written reply that passes every check. `make test` grades it, so a check that no reply could pass fails the build. Required when the case checks the reply.
- `bad.md` (optional): a reply with known faults. `make test` confirms it fails.
- `committed/` (optional): files copied over the skill's fixture before it is committed, for a case that needs its own committed files, such as a project config.
- `dirty/` (optional): files copied over the skill's fixture after it is committed, and left uncommitted, for a case that needs a dirty working tree.

A skill whose cases need code to work on names a folder in its `config.json` as `"fixture"`. Every case of that skill starts in a copy of it, committed as a git repository on `main`. Without one, each run starts in an empty folder.

Besides each case's checks, every reply except in a `"fires": false` case must pass [hooks.py](hooks.py): the skill's lint finds no errors, and the reply holds nothing but requirement, draft, and question lines (and the "N more open questions" line), except that its last line may be the saved line, ``Saved to `<path>`.``, in that wording only ([#52](https://github.com/nibirsharif/agent-skills/issues/52)).

## Running

Run every case through Claude Code, or name cases:

```bash
make eval SKILL=write-spec
python3 evals/run.py write-spec prd-solar-monitoring clean-feature
```

The runner loads this repo's skills as a plugin, so no install is needed. If write-spec is also installed with `make install`, it loads twice; run `make uninstall` first for a clean routing result. All runs start in parallel, so a full run takes about as long as the slowest case. Options:

- `MODEL=sonnet` (`--model`): the model for the agent.
- `RUNS=3` (`--runs`): run each case 3 times. Agents vary between runs, and whether a skill fires varies most, so read routing cases over several runs.
- `JUDGE=1` (`--judge`): also grade each case's `expectations` with an LLM judge, one more call per run.
- `--agent "my-agent --print"`: another agent command, which takes the prompt as its last argument. Checks that need a transcript are then reported as skipped.

```bash
make eval SKILL=write-spec MODEL=sonnet RUNS=3 JUDGE=1
```

Replies, run stats (turns, time, cost, how often the lint ran or was blocked, and which skills fired), full transcripts (`.jsonl`), judge results, and any error output are saved in `runs/`, which git ignores. Work through each case's "Review by hand" list: the checks cannot tell whether a value was invented.

## The suite on Claude Code 2.1.332

On 28 November 2026 the suite was run at 3 runs with the judge for [#48](https://github.com/nibirsharif/agent-skills/issues/48), whose change is in `saving.md` and a new script, neither of which a chat-only case reads. It passed 26 of 45. The skill as on `master`, run the same hour in a separate checkout, passed 23 of 42, and on those same 14 cases the changed skill also passed 23 of 42. On 27 November, with Claude Code 2.1.327, the unchanged skill had passed 41 of 42. The model ID is `claude-sonnet-5-5` in all three.

| Case | `master`, 2.1.332 | Changed, 2.1.332 | What fails on 2.1.332 |
|------|-------------------|------------------|-----------------------|
| `assume-defaults` | 0 of 3 | 0 of 3 | Eight questions where the case allows seven, and `Proposed: reject the reset link.` on the question about an expired link, which the case's pattern for a proposed business decision matches. |
| `clean-feature` | 0 of 3 | 1 of 3 | Four questions where the case allows three. |
| `vague-only` | 1 of 3 | 0 of 3 | Seven to nine questions where the case allows six. |
| `propose-system` | 0 of 3 | 0 of 3 | A sentence before the reply, such as `Linting is done; returning the open questions now.` |
| `prd-solar-monitoring` | 0 of 3 | 0 of 3 | No `Where` requirement for the add-on of FR-4.4. |
| `followup-answers` | 1 of 3 | 1 of 3 | A sentence before the reply, and nine open questions where the case allows seven. |
| `followup-first-requirements` | 1 of 3 | 2 of 3 | A sentence before the reply. |
| `code-no-facts` | 2 of 3 | 1 of 3 | Four questions where the case allows three, and once a status code from the code in the reply. |
| `labelled-rows` | | 3 of 3 | |
| The six other cases | 18 of 18 | 18 of 18 | |

- The same cases fail with and without the change, on the same checks, so the fall is not the change's. What the cases read did not change between 27 and 28 November either: the commits between are records.
- Two things moved. Replies ask more questions: the bounds that fail were set with room above what 2.1.327 asked. And a sentence before the reply, about 1 reply in 40 on 27 November ([below](#a-sentence-before-the-reply)), is in 8 of the 42 `master` replies.
- The same day's runs on a large document point the same way. The real run's document, which on 2.1.327 gave 38 requirements and 15 questions, gave 28 to 49 requirements and 72 to 116 questions in three runs ([baseline-lost.md](benchmark/baseline-lost.md)).
- Looked into for [#59](https://github.com/nibirsharif/agent-skills/issues/59): [below](#what-moved-and-what-was-changed).

### What moved, and what was changed

[#59](https://github.com/nibirsharif/agent-skills/issues/59). On 28 November the suite was run on unchanged `master` with both Claude Code versions the same hour, 3 runs with the judge, on `claude-sonnet-5-5`:

| Claude Code | Passed | Questions in the 42 replies | Replies that open with a sentence |
|-------------|--------|-----------------------------|-----------------------------------|
| 2.1.327 | 42 of 42 | 151 | 0 |
| 2.1.332 | 26 of 42 | 196 | 2 |

So the fall follows the Claude Code version. Every run of both read the same `ears-rules.md`, `examples.md`, and `drafts.md`, and a run's output and thinking tokens are the same on both (about 3,000 and 1,350). What changed in Claude Code is not known: its system prompt is not in a transcript.

**Three changes to the skill.** All are in what every run reads, which is 5,327 words of the 5,330 allowed, from 5,312.

| What moved on 2.1.332 | The change | Before, on 2.1.332 | After |
|-----------------------|------------|--------------------|-------|
| A sentence before the reply: "Returning the linted requirements and open questions now." | Step 7 of the workflow has the agent write the line `Checking for drafts.` before it reads `drafts.md`. | 16 of 120 replies in three suite runs, 15 of them in the 27 of `propose-system`, `followup-answers`, and `followup-first-requirements` | 1 of 249 replies in the six suite runs since, and 0 of the 54 of those three cases |
| A coverage-gap question about the named system failing at its own response: "What does the booking service do when storing a booking fails?" | The trigger-failing gap is a system or device the requirement names, or a message the response sends that is not delivered, and the same bullet says that the named system failing at its own work is never a gap. | In 9 or 10 replies of each suite run, and in none on 2.1.327 | In 0 of 45 replies of the last suite run, and in 0 of 18 more of `clean-feature` |
| "Where the battery add-on is installed" written with `While`, in `prd-solar-monitoring` | The first keyword question names an installed module or add-on as a feature, and no longer asks whether it "cannot change while the system runs". | `While` in 9 of 9 replies, and in 0 of 6 on 2.1.327 | `Where` in 18 of 18 |

- **Why the line works.** On 2.1.332 the agent says what it is doing once in about four runs of ten. In the three suite runs on the unchanged skill, 33 replies had such a line between two commands ("Lint is clean; reading the final drafting step before I reply.") and none of them opens with a sentence; 16 of the 87 others do. The line gives that sentence a place before the last step. The agent wrote it in 217 of the 231 replies that reach step 7, and the one reply that opened with a sentence since is one that did not write it. A person in an interactive session sees `Checking for drafts.` above the reply.
- **Why own-work failures are not gaps.** Every response can fail inside the system that performs it, so the question fits every requirement and tells the user nothing about this feature. No reference list of the [benchmark](benchmark/README.md) holds one: the failures the references count are a named device (the temperature sensor) and a delivery (a webhook, a reminder email), which the rule still asks about.
- **Where the sentence about own work stands matters.** It was first the last clause of the section's closing sentence. `clean-feature` then still asked what happens when creating its CSV file fails in 4 of 18 replies (8 of 9 before any change). In the bullet that names the failures, and with `generating` among its examples, 0 of 18 replies asked it.
- **A rule that was tried and not kept:** about a statement that gives only an impression, or does not say what the system does, ask what it means and its system, "nothing else yet". `vague-only` then asked 4 or 5 questions, and the benchmark fell to 36 of 49, with dev-two-factor, the one-line idea, at 2 of 5 where it had been 5 of 5 in three runs: the questions it cut are open decisions of that reference.
- To stay inside the budget two sentences of `ears-rules.md` that state no rule were cut: the names behind the EARS acronym, and the opening sentence of the coverage-gap section.

**The benchmark**, three runs of the ten inputs on the text as it was before the sentence about own work moved into its bullet (it was not run again after), scored as in [after-trace.md](benchmark/after-trace.md) by the same judge model, against the three runs on `master` recorded there (both on 2.1.332):

| | `master`: run 1 | 2 | 3 | Changed: run 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| dev: open decisions found, of 26 | 23 | 23 | 23 | 22 | 22 | 23 |
| hold: open decisions found, of 23 | 17 | 18 | 19 | 18 | 17 | 16 |
| Total, of 49 | 40 | 41 | 42 | 40 | 39 | 39 |
| Questions | 72 | 85 | 86 | 80 | 83 | 82 |
| Requirements written | 21 | 18 | 21 | 20 | 19 | 22 |

The changed runs find 118 of 147 against 123, at the low end: the highest and lowest runs differ by three, the least the benchmark counts as a change. The three runs recorded for #48, whose change no chat reply reads, were 40, 39, and 40. Five of the six misses that `master` did not have (the text of the inline errors in hold-signup-form twice, a cursor that is not valid in hold-search-api twice, a delivery that fails after the last retry in dev-webhooks once) are in replies that ask ten questions and announce one to five more behind the limit. The sixth is one hold-smart-lock reply that did not ask about a door left open. None is a failure the rule now leaves out, and dev-two-factor is 5 of 5 in all three. Invented values were not scored.

**Bounds changed in the cases.** A question that is a real open decision is not a fault, so where the replies on 2.1.332 ask only such questions the bound moved, and each case's `description` now lists the decisions it counts:

| Case | Bound | The open decisions |
|------|-------|--------------------|
| `assume-defaults` | 9 questions, from 7 | The expiry time; what the rate limit counts per; how many requests in what window; what the account service does over the limit, at an expired link, for an address that is not registered, and when the email is not delivered; what an opened link does; whether a link can be used more than once, which the skill's own example calls a single-use reset link. |
| `vague-only` | 9, from 6 | For the login: its system, what a user submits, what it does when the details are right and when they are wrong, and what makes it secure. For the speed: the component, the operations, the threshold, and the span it is measured over. The benchmark's reference for dev-two-factor counts the same kinds of question as open decisions. |
| `followup-first-requirements` | 7 open questions, from 6 | Which system charges the fine, what a day is, when the fine is charged, and what the loan service does for a person who is not a member, for a book already on loan, for a scan that identifies no book, and when the kiosk or the loan service fails. |
| `propose-system` | 4, from 3 | The system, which instant is the time of the upload, a reading whose timestamp is not later than it, and a reading whose timestamp is missing or cannot be read. |
| `code-no-facts` | 5, from 3 | Whether time slots that touch overlap, a missing room or time slot, a room that does not exist, a time slot that ends before it starts, and a person who is not an employee. |

Three patterns changed as well:

- `assume-defaults`: the pattern for a proposed business decision matched `Proposed: reject the reset link.` on the question about an expired link. "Expire" gives that refusal, as the skill's own example for a link that expires writes it ([#27](https://github.com/nibirsharif/agent-skills/issues/27)), so the pattern now leaves out a question about what the account service does. A new check fails a proposal that holds a time or a count, since the input gives none, and a `bad.md` holds a proposed expiry time, a proposed key for the rate limit, and a proposed number of requests. The check first failed any number, and so `Proposed: reject the request with HTTP status 429.`, in 2 of 21 replies; a status a standard sets is not a business decision, and the benchmark never counts a proposal as an invented value, so it is narrowed.
- `code-no-facts`: the check for a status code from the code matched `Proposed: reject the booking and return HTTP status 400.` on a question about a missing or not valid value. That 400 does not come from the code: 2 of 9 replies to the same input with no project propose it, as 3 of 21 with the project do. The check now reads the lines outside a proposal.
- `draft-slots`: the pattern for the late-fee draft wanted `the [Q-NNN] shall`, and a draft that keeps the input's sentence starts with `The [Q-NNN] shall`. It accepts both.

Not changed: `clean-feature` (3 questions), `nfr-ids` (3), `followup-answers` (7 open), `draft-slots` (10), and every other check.

**The suite after the changes**, 15 cases at 3 runs with the judge, `claude-sonnet-5-5`, Claude Code 2.1.332, 29 November 2026: **44 of 45**, none at the usage limit. Two runs earlier the same day, before the sentence about own work moved into its bullet and before `assume-defaults` counted its ninth decision, passed 39 and 42 of 45.

Still open:

- The one miss: a `prd-solar-monitoring` reply whose first ten questions hold none about quiet hours, so FR-3.5 has neither a requirement nor a question in the reply, with 30 more questions announced behind the limit. It is 1 of the 21 replies to that case on 2.1.332.
- One `draft-slots` reply of the 249 opened with "Running the final check is done; I'm sending the requirements and questions now."
- The 0 of 18 for the CSV file is against 4 of 18, a difference that chance gives about 1 time in 20.
- Whether the questions that the bounds now allow are too many for a user is not answered here. A reply is larger on 2.1.332 than on 2.1.327: 196 questions against 151 in the same 42 runs before the change, and 190, 177, and 172 after it. The large document of the [lost-statements baseline](benchmark/baseline-lost.md), 88 to 189 questions a file, was not run again.
- The other skills' suites were each run once on 2.1.332 and moved little: write-plan 28 of 30, write-tasks 32 of 33, verify-spec 25 of 27, implement-task 48 of 54, build-phase 41 of 42. Five of their 186 replies report the step just finished, as write-spec's did. They are listed in the issue and not looked into.

## Questions about the code

`code-facts` and `code-no-facts` are the cases for [#22](https://github.com/nibirsharif/agent-skills/issues/22): write-spec may ask about a fact in a named system's code that would change a requirement, and writes no requirement from the code. All runs on `claude-sonnet-5-5` with Claude Code 2.1.327, 24 November 2026.

| Wording | `code-facts` | `code-no-facts` | What the misses were |
|---------|--------------|-----------------|----------------------|
| The lookup as a line under Before writing | 2 of 3 | 0 of 3 read the code | 4 of the 6 runs never looked at the project, so they read neither the rules for the code nor the code: the `code-facts` miss, which wrote the 30 days as a requirement, and all three `code-no-facts` runs, whose replies passed without the code. The case now also checks that the code was read. |
| The lookup as Workflow step 2 | 5 of 6 | 6 of 6 | All 12 runs listed the project and read the rules. The miss read search results in place of the files and never saw the rule in `schema.sql`. Two `code-no-facts` runs were first marked failed by a check that expected a path with a slash; their replies were right. |
| The same, and each file read in full | 3 of 3 | 15 of 15 | The whole-suite run with the judge, and 12 more `code-no-facts` runs the same night. All 18 runs read each file in full, 4 files at most. |

In the 10 passing `code-facts` runs both questions name the right file, the three other statements are written from the input's words, and the 30 days are not written. Five of them also ask, naming a file, whether a cancelled booking still counts as a stored booking. No `code-no-facts` run asked a question because of the code or put its status 400 in the reply.

Not measured: the limit of 5 files, since the cases' project holds 5; a large project, where 5 files may not hold the fact; and the real project of [the first real run](../real-runs/2026-11-17.md), which was not run again.

### A shorter wording, not kept

The rules in `code-facts.md` are 809 words. A cut to 664 words was tried the same day and not kept. It removed what the rules repeat from `SKILL.md` and `ears-rules.md` (when to read them, the limit of 10 questions, that the code is not input), the reasons given for two rules, and the requirement lines of the example.

| Rules | `code-facts` | `code-no-facts` | `propose-system` |
|-------|--------------|-----------------|------------------|
| Cut | 9 of 9 | 13 of 15 | 6 of 6 |
| 809 words | 3 of 3 | 15 of 15 | 3 of 3 |

- Both `code-no-facts` misses opened the reply with "Lint is clean, so here are the requirements." before a correct reply. With this few runs a split of 2 in 15 against 0 in 15 comes up by chance about 1 time in 4, so the cut is neither shown to cause the line nor cleared. It saved only words the budget does not count, so the 809 words stay.
- One `code-facts` run on the cut rules read a search's output in place of the files, as the miss under the second wording did. The files are short, so the output showed both facts and the run passed.
- The first cut, of 642 words, had dropped the line about a system in a `Proposed:` the user has not confirmed. That line is used: 4 of the 9 `propose-system` runs opened the rules with only such a system, and none read code.
- The whole-suite run on the cut rules was 33 of 36. Besides one of the `code-no-facts` misses, two `ask-location` replies put a sentence before the question, such as "No target is set, so I'm asking before writing anything." `ask-location` does not open these rules. It missed the same way three times on 19 November, and passed 3 of 3 before and after that run the same day.

## Drafts

`draft-slots` is the case for [#21](https://github.com/nibirsharif/agent-skills/issues/21), and `propose-system` and `vague-only` check drafts too: a statement that lacks only a system name or a value is shown as a `Draft:` line below the questions, and an impression gets none. The rules are in the skill's `references/drafts.md`, which the workflow opens only after the requirements and questions are linted. Read up front, the same rules made every reply ask fewer questions: see the [benchmark record](benchmark/after-drafts.md). All runs on `claude-sonnet-5-5` with Claude Code 2.1.327, 25 November 2026, 3 runs each with the judge.

| Run | Passed | What the misses were |
|-----|--------|----------------------|
| The suite, first wording of `drafts.md` | 35 of 39 | Two replies opened with a sentence: "No statement lacks a value that a question asks for, so there are no drafts." in `clean-feature`, and one about the lint in `propose-system`. `drafts.md` now ends by saying what the reply's first line is, also when no draft was added. One `draft-slots` reply asked 9 questions where the case allowed 8; it allows 10 now. One `prd-solar-monitoring` reply wrote an installed add-on with `While`. |
| The suite, after that fix | 37 of 39 | No reply opened with a sentence. `nfr-ids` asked a fourth coverage question, with no draft involved. One `draft-slots` reply wrote the passive late-fee statement with the system of the statements around it; the input now says "The system adds a late fee", as `prd-solar-monitoring` does for its statement with no system. |
| `draft-slots` alone, 6 runs, after that | 5 of 6 | One reply wrote a draft for "Paying must be quick". The rule against a draft for an impression now names `fast`, `secure`, and `quick`. |
| The six cases a draft can appear in, after that | 18 of 18 | `draft-slots`, `vague-only`, `propose-system`, `prd-solar-monitoring`, `clean-feature`, `assume-defaults`. |

Not measured: the follow-up turn with drafts. `followup-first-requirements` and `followup-answers` passed 6 of 6 in each suite run, but their first replies, which the input quotes, hold no draft.

## A sentence before the reply

[#42](https://github.com/nibirsharif/agent-skills/issues/42): some replies open with one sentence about the step the agent just finished, such as "No target is set, so I'm asking before writing anything." or "Lint is clean, so here are the requirements." Everything after the sentence is right. All runs below are on `claude-sonnet-5-5` with Claude Code 2.1.327, 26 and 27 November 2026.

**The location question.** `ask-location`, 20 runs at a time:

| Skill text | Passed | The misses |
|------------|--------|------------|
| `master` at 0.20.0 | 18 of 20 | Both open with the sentence. |
| A rule in `SKILL.md` that the last message is the reply and never starts with a sentence about what was found, with two of the sentences as examples | 16 of 20 | All four open with the sentence. Not kept. |
| `scripts/target.py` reads the config and prints the question | 60 of 60, then 5 of 6 in two whole-suite runs | One reply: "No target is known, so I can't write the requirements yet." |

- Without the script the agent looked for the two config files itself, in two or three commands of its own choosing, and some runs listed the user's home folder. In the 40 runs without it, the 14 that had a thinking step before the last message all passed, and 6 of the other 26 opened with the sentence: with no thinking step, what the agent concluded from its lookups went into the reply.
- With the script, the last thing the agent reads is the question itself, and it runs one command where it ran two or three: 5 turns for 7, and $0.125 a run for $0.137. No run with the script had a thinking step before the last message, so the 65 of 66 are all of the kind that missed 6 of 26.
- The three batches of 20 differ in one sentence each (below); the two suite runs are on the text that was kept.

**A sentence before the script runs.** In 12 of the 66 runs the agent wrote a sentence before the command, such as "No path named; run target.py." The eval grades the last message only, so these runs pass, and a person in an interactive session sees that sentence above the question. No run without the script had one. Two wordings against it changed nothing and were not kept: "Write no text between tool calls." in `SKILL.md`'s Output (2 of 20, against 3 of 20 without it) and "Write no text before the command" beside the step in `saving.md` (6 of 20).

**Every other reply.** Not fixed. Two whole-suite runs with the judge, 14 cases at 3 runs each:

| Run | Passed | The misses |
|-----|--------|------------|
| The lint's last line reworded to "When you send the reply, start it with its first FR-, NFR-, or Q- line: no sentence before it, and no word about this lint." | 38 of 42 | Two open with a sentence: the one `ask-location` miss above, and a `followup-first-requirements` reply that explained why it kept a wording the lint had marked `CHECK`. The reworded line was the last thing that reply's agent read, so it was not kept. The other two: `nfr-ids` asked a fourth question, and `draft-slots` wrote no requirement for its one complete statement. |
| The text that was kept | 41 of 42 | `code-no-facts` opened with "No statement qualifies for a draft, so the reply stays as linted." |

So about 1 reply in 40 that holds requirements still opens with a sentence (2 of the 72 here), as before the change, and a suite run of 42 has one more often than not. Each of them reports the step just finished: the lint, or the drafts. A rule against it is already the last thing the agent reads in both places, in the lint's last line and at the end of `drafts.md`. Showing that a further change helps at this rate needs a few hundred runs. It is left as it is: a person reads the reply, and the sentence changes neither the lines after it nor the saved file.

On Claude Code 2.1.332 the rate rose to 16 replies in 120, and a line the agent writes before its last step brought it to 1 in 207: see [what moved, and what was changed](#what-moved-and-what-was-changed) ([#59](https://github.com/nibirsharif/agent-skills/issues/59)).

`spec-dir`, the new case for the folder the script prints, passed 6 of 6 in the two suite runs: every run ran the script, read neither config file itself, and saved to `docs/specs/password-reset/requirements.md`. Three runs before them did the same and were failed only by [hooks.py](hooks.py), which did not yet allow the last line that states the saved file's path.

## The size of a spec

Measured for [#44](https://github.com/nibirsharif/agent-skills/issues/44), 27 November 2026 (`claude-sonnet-5-5`, Claude Code 2.1.327); no rule of write-spec changed. The benchmark's follow-up turn now has a size measure, counted by [benchmark/size.py](benchmark/size.py): 1.82 requirements for each input statement after the turn (71 for 39 in each of three runs), about a third of them from coverage-gap answers, and 37 questions still open. The baseline, and the two options for write-spec that were tried and not taken (coverage gaps one level deep, and a size line at the end of the reply), are in [benchmark/baseline-size.md](benchmark/baseline-size.md). The same script counts a saved requirements file by source; the real run's 29 requirements are in [its record](../real-runs/2026-11-17.md#the-29-requirements-by-source).

## Adding a case

Copy a case folder, write the input, and write `golden.md` first. Then write checks that the golden passes and that a plausible wrong reply fails, and run `make test`.
