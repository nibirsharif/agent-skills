# write-spec

Instructions the agent follows: [skills/write-spec/SKILL.md](../skills/write-spec/SKILL.md). This page is for you: when to use it and what to expect.

## Overview

Turns a feature description, user story, or rough requirements into EARS requirements: one `shall` sentence each, using the While, When, Where, and If-then patterns, naming the one system that acts. Functional requirements are `FR-001` onwards, non-functional ones `NFR-001` onwards, and questions `Q-001` onwards.

It writes every requirement the input fully supports and asks a question for each gap. It never invents a system, a value, or a threshold, even when you say "assume defaults": it asks, and proposes a value only when your input or a named standard (WCAG, SPF/DKIM/DMARC) gives one.

It writes requirements from your words only, never from what your code does today. When your input names a system that the project has code for, it reads a few of that system's files and asks about a fact there that would change a requirement, naming the file.

## When to use it

Type `/nibirsharif-skills:write-spec` (or `/write-spec` when installed from a clone). The agent never starts this skill on its own.

- You have a PRD, a story, or a paragraph and want testable requirements from it.
- You have vague "should" statements to tighten.
- You want to extend an existing `requirements.md` with new input or answers.

It does not write Given/When/Then scenarios, PRDs, design documents, or code. Ask for those and it says so and offers EARS instead.

## Output

A reply that is only requirement lines, then question lines, then draft lines, at most 10 questions at a time. When more are open, a line after the questions says how many. A reply that saved a file ends with one more line, ``Saved to `<path>`.``

```
FR-001: When a user submits an email address on the Forgot Password page, the auth service shall send a reset link to that address.

Q-001: What does the auth service do when the address is not registered? Proposed: send no email.

Q-002: In which time zone is 02:00 measured?

Draft: When the time reaches 02:00 [Q-002], the auth service shall delete every reset link that was sent more than 24 hours earlier.
```

A `Draft:` line is a statement that lacks only a system name or a value. It shows the requirement your answer will produce, with the question's ID where the missing part goes, so a reply of questions still shows what each answer unblocks. A draft is not a requirement: it has no ID and is never saved.

Answer by ID. `accept Q-001, Q-004` takes those proposals; `accept all proposed` takes every proposal. Changed requirements come back marked `(changed)`, newly unblocked ones `(new)`, and a draft whose questions are all answered comes back as a requirement.

Set `spec_output_dir` in [the config](../README.md#configuration) and the result is saved to `<spec_output_dir>/<feature-name>/requirements.md`, which write-plan reads next. Without it, and with no path in your request, it asks where to save before writing anything; answer with a path or `chat only`, and nothing is written for `chat only`.

When the input is a document in your project whose statements carry labels, such as the numbered rows of a product requirements document (`PL-07`, `FR-A3`), the saved file names every one of them: in the `Source` comment of the requirement or the question a row became, or under Out of Scope with the document's reason when the row is outside what the file covers. After each save the skill runs a script that compares the document's labels with the file and lists the rows the file names nowhere, and it settles each before it replies.

### A document too large for one spec

An input with more than 20 statements (rows, list items, or sentences that each state a behaviour or a property) gets a proposal instead of requirements:

```
`docs/product-requirements.md` holds 62 statements, more than one spec takes. Proposed features, in build order:

- `foundation`: PR-01 to PR-06, PR-58. Staff sign in, and each clinic sees only its own records.
- `appointments`: PR-07 to PR-24. An owner books, moves, and cancels an appointment. Needs `foundation`.

In no feature: PR-42, PR-61 (release 2).

Which feature should I write first, or what should change in the split?
```

Each feature is something a user can see working and that can merge on its own, never a technical layer, and takes at most 20 statements. Rules that hold everywhere (signing in, accessibility) go in one feature named `foundation`, which the others need and do not repeat. Nothing is written until you answer:

- **Name a feature** and it saves the list as `features.md` beside the feature folders and writes that feature, to `<feature>/requirements.md`. Later, in any conversation, ask for a feature by name or for the next one.
- **Change the split** (move a row, join two features, rename one) and it replies with the whole proposal again.
- **Say you want one spec** and it writes one, as before.

A requirement of another feature is named with its feature, `foundation/NFR-002`. Where your feature adds a page or a change that such a requirement holds for, its file says so in one line, `The fees page of the web app shall meet foundation/NFR-002.`, which write-plan plans and verify-spec judges by the sentence it names. The rules are in [splitting.md](../skills/write-spec/references/splitting.md).

## FAQ

**Why 20?** It is measured. On one document cut at 20, 30, 40, 80, and 160 rows, a file of 20 rows asked about 4 of the 6 cases its first rows leave open, and a file of 30 rows or more about 1.75: the larger file loses no row, but it stops asking what each requirement leaves undecided. The runs are in [baseline-sizes.md](../evals/write-spec/benchmark/baseline-sizes.md).

**How do I know the split left no row out?** For a document with labelled rows, `python3 <write-spec folder>/scripts/split.py <document> <features.md>` prints `UNASSIGNED <label>` for a row in no feature and not in the `In no feature:` line, and `TWICE <label>` for a row in two.


**Why does it ask new questions after I answer?** Every reply checks the whole set of requirements for cases nothing decides yet: a trigger that fails (not valid input, a timeout, a named system or device that fails, a message that is not delivered), the other side of a condition, and what a user receives when a `shall not` refuses a request. It does not ask what a system does when its own work fails, such as storing a record. Your answers add requirements, and those can open such cases.

**What is the line `Checking for drafts.` above the reply?** A progress line, written before the last step. The reply is what follows it: the requirement, question, and draft lines, and after a save the `Saved to` line. Without that line, on Claude Code 2.1.332, about 1 reply in 8 opened with a sentence about the step the agent had just finished, such as "Lint is clean, so here are the requirements."; with it, 1 in 207 does. The lines after such a sentence are not affected ([#42](https://github.com/nibirsharif/agent-skills/issues/42), [#59](https://github.com/nibirsharif/agent-skills/issues/59)).

**Why does it ask which system, when my project has only one?** A requirement must name the system that acts, and the skill never writes a name you did not give. It does look at your saved requirements files, the root README, and the top-level folder names, and when they point to one system it asks with that name as `Proposed:`. Reply `accept Q-001` to use it.

**Why does a question name a file in my code?** Your input named a system the project has code for, and that code shows something that would change a requirement: a statement relies on something the code does not do or record, the code enforces a rule that your input does not mention and that stops a response from happening as you stated it, or the input says what the system does today and the code does otherwise. The question states the fact and its file so you can check it, and carries no proposal: whether the code or the input is right is your decision. It reads at most 5 files for a system, found by searching for your input's own words, so on a large project it can miss a fact. It never asks about what the feature changes, or about how the code is built.

**A behaviour with a deadline became two requirements. Why?** The behaviour is an `FR` and the threshold is an `NFR`, so the plan can place the threshold with the behaviour it constrains. A timeout that triggers a response stays functional.

**Why so many questions?** Each is one decision you would otherwise find out about in code review. Accept the proposals you agree with and answer the rest.

**How do I know it did not skip a row of my document?** For a document with labelled rows, the file names each label, and you can run the check yourself: `python3 <write-spec folder>/scripts/trace.py <document> <requirements.md>` prints `MISSING <label>` for each row the file never names, and `0 named nowhere` when there is none. It compares labels, not meaning, so it cannot tell you that a requirement says what its row says. A document with no labels, and an input pasted into the chat, are not checked this way ([#48](https://github.com/nibirsharif/agent-skills/issues/48)).

**Can I renumber?** No. IDs are never reused: withdrawn requirements keep their line as `Withdrawn.`, and answered questions become `Closed. <the question> Answer: ...`, so the file keeps both what was asked and what you decided.

## Verifying results

- Every requirement names one system and can be checked by a test.
- No value in a requirement is one you did not give or confirm, and none comes from the code.
- A question that names a file states something that file really shows.
- Each question is one decision, not two.
- The saved file keeps its IDs across updates.
- For a document with labelled rows, `scripts/trace.py` prints no `MISSING` line, and a row named under Out of Scope is one the document or you put there.

## Related skills

First step of the chain: **write-spec** → [write-plan](write-plan.md) → [write-tasks](write-tasks.md). Open questions stay in `requirements.md` until you answer them here; the later skills treat requirements that wait on them as blocked.

## Acknowledgements

- write-spec was inspired by the [EARS Specification Writer prompt](https://gist.github.com/tsaqib/03080922501618c3594678551b8c3810) by [@tsaqib](https://github.com/tsaqib).
- EARS (Easy Approach to Requirements Syntax) was created by [Alistair Mavin](https://alistairmavin.com/ears/) and colleagues at Rolls-Royce.
