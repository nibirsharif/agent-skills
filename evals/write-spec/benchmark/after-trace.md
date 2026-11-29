# After a file names every labelled statement

The change for [#48](https://github.com/nibirsharif/agent-skills/issues/48). When the input is a document in the project whose statements carry labels, the saved file names every label, and a script, `scripts/trace.py`, lists the labelled statements the file names nowhere. The skill runs it after each save and settles each one: a requirement or a question, the label added to the lines that already say what the statement says, or the label under Out of Scope with the input's reason. The rules are in `references/saving.md`, which is read only when a file is saved.

All runs on `claude-sonnet-5-5` with Claude Code 2.1.332, 28 November 2026, three runs of each input. The state before is in [baseline-lost.md](baseline-lost.md): a first reply did not lose rows in any of 9 runs, though it did in the real run of 27 November, and a file that had already lost 23 rows kept them lost in 2 runs of 3.

## The three options

Each was written into the skill and run three times on both inputs. The counts are [lost.py](lost.py)'s: the rows that no line of the file or the reply names, of 68, and in brackets those of the first release, of 55.

| | dev-parcel-lockers (first reply) | dev-parcel-lockers-update (a file with 23 rows lost) | Cost of a run |
|---|---|---|---|
| The skill as it was | 13 (1), 13 (1), 13 (1) | 13 (1), 35 (23), 34 (22) | $0.87 and $0.59 |
| 1. A check before the reply: the rules below, the agent goes through the labels itself | 0, 0, 0 | 0, 0, 0 | $1.07 and $0.69 |
| 2. The same rules, with the script | 0, 0, 0 | 0, 0, 0 | $0.87 and $0.70 |
| 3. A `Left out:` line in the reply | 1 (1), 1 (1), 1 (1) | 36 (24), 13 (1), 1 (1) | $0.91 and $0.58 |

- **Options 1 and 2 both leave no row unnamed, in 6 runs of 6 each.** Read by hand, the lines that name a row are about that row: the rows that name a feature in a few words each got a question (`Who receives the weekly email digest?`, `Which notification preferences can a resident set?`), the later-release rows are in the `Source` comment of the question that asks which releases the file covers or, after the answer `release 1 only`, under Out of Scope with that reason, and `FR-H3`, `Offline operation`, is added to the `Source` comments of the requirements written from the section that spells it out. In the update input all 23 lost rows got requirements or questions in 6 runs of 6.
- **Option 2 is the one taken.** On these runs the rule alone did as well. The script is kept for three reasons. The failure it is for is a run that goes short, and such a run broke the rule it already had, a question for every statement that could not be written. In 2 of the 6 runs of option 1 the agent wrote a label check of its own in the shell, so a script is what it reaches for, and one that is written and tested costs it nothing to write. And the user can run it: until now the only way to find a lost row was to read the file beside the document.
- **Option 3 does not fix the file.** In the update input one run said nothing about its 23 lost rows, one named the 23 in a `Left out:` line and wrote nothing for them, and one read the document again. On a first reply it adds three or four lines that list the background sections of the document, and it would be a new line of the reply format.
- In 5 of the 6 runs of option 2 the script's first run already printed `0 named nowhere`: with the rule read before writing, the agent names the labels as it writes. In the sixth it printed one row, which the agent then settled.

## Option 2, read by hand

| Input | Run | Requirements | Questions | In a requirement | In a question | Under Out of Scope | Lost |
|-------|-----|--------------|-----------|------------------|---------------|--------------------|------|
| dev-parcel-lockers | 1 | 12 | 169 | 5 | 63 | 0 | 0 |
| | 2 | 10 | 134 | 6 | 62 | 0 | 0 |
| | 3 | 8 | 157 | 2 | 66 | 0 | 0 |
| dev-parcel-lockers-update | 1 | 28 | 115 | 19 | 37 | 12 | 0 |
| | 2 | 31 | 115 | 20 | 36 | 12 | 0 |
| | 3 | 28 | 109 | 18 | 38 | 12 | 0 |

- Run 1 of the first reply was read row by row: for each of the 68 rows, the first line that names it is about what the row says. The other five were read for the rows a reply is most likely to pass over, the two area rows, and the later-release rows.
- Each reply's `<N> more open questions after these.` line counts the questions the file holds, including those the script's rows added, and each file passes the lint.
- The rules as they ship have one more sentence, for an agent that cannot run commands. Both inputs were run three more times on them: no row unnamed in 6 runs of 6, with 8 to 11 requirements and 131 to 146 questions on the first reply and 27 to 29 and 105 to 115 on the update.
- The requirement counts are low and the question counts high because most rows name no system, and the skill asks which system acts before it writes. That is as before the change (12 to 16 requirements and 88 to 189 questions) and is not what this issue is about.

## The real run's document, with the change

The document of the second real run, in a scratch folder as in [baseline-lost.md](baseline-lost.md), three runs. All three files name all 62 rows, with 42, 47, and 45 requirements and 126, 127, and 104 questions. In one run the script's first run printed one row, which the agent then settled.

The file that run saved on 27 November is the one the issue reports: 38 requirements, 15 questions, and 30 of the 62 rows named nowhere. It was put back in the project copy and two of its questions were answered in a new conversation, three runs. The answers are not about the 30 rows.

| Run | Requirements | Questions | Rows no line names | The 30 became |
|-----|--------------|-----------|--------------------|---------------|
| The file of 27 November | 38 | 15 | 30 | |
| 1 | 40 | 60 | 0 | 21 new questions, 1 requirement, 8 under Out of Scope |
| 2 | 40 | 51 | 0 | 20 new questions, 1 requirement, 8 under Out of Scope, 1 added to a line the file held |
| 3 | 40 | 51 | 0 | 21 new questions, 1 requirement, 8 under Out of Scope |

- The 8 under Out of Scope are rows of a later phase, which the file's Scope already left out without naming them.
- Three earlier runs of this turn ended at the account's usage limit before the script ran. They are void and not counted.

## The ten other inputs

The rules of this change are in `saving.md`, which a chat-only reply has no need to read: 0 of the 30 runs before and 2 of the 30 after opened it. So 28 of the 30 runs after read the same text as before, and the scores are unchanged.

| | Before: run 1 | 2 | 3 | After: run 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| dev: open decisions found, of 26 | 23 | 23 | 23 | 22 | 22 | 22 |
| hold: open decisions found, of 23 | 17 | 18 | 19 | 18 | 17 | 18 |
| Total, of 49 | 40 | 41 | 42 | 40 | 39 | 40 |
| Requirements written | 21 | 18 | 21 | 20 | 22 | 20 |
| Drafts shown | 19 | 17 | 15 | 18 | 13 | 16 |
| Replies with neither | 1 | 1 | 1 | 1 | 1 | 1 |
| Invented values | 0 | 0 | 0 | 0 | 0 | 0 |

- Scored as in [after-drafts.md](after-drafts.md): the open decisions by a judge model, `claude-opus-5-5`, with the same instructions. A difference of fewer than three in a total is no change, and no run differs from another by more.
- Invented values: the same judge model was given each input and reply and asked to list every system, value, name, or behaviour in a requirement or a draft that the input did not give. It listed none in 60 replies. Four of the replies after the change were read by hand beside their inputs and agree.
- The reply with neither a requirement nor a draft is dev-two-factor in all six runs, the one-line idea.

## The eval suite

The suite at 3 runs with the judge passed 26 of 45, with the new case `labelled-rows` 3 of 3. The skill as on `master`, run the same hour, passed 23 of 42, and the changed skill passed 23 of 42 on those same cases, failing the same checks. On 27 November, with Claude Code 2.1.327, the suite had passed 41 of 42. The fall is not this change's: see [the eval README](../README.md#the-suite-on-claude-code-21332).

## Not measured

- A first reply that goes short, with the change. None of the runs here did, so the script's `MISSING` lines were needed once in 6 first-turn and update runs. What it does to a file that has lost rows is the update input.
- A document with no labels, and an input pasted into the chat with no file saved. The script reads a document and a file, so neither is checked, and the rule that every statement gets a requirement or a question is all they have.
- A hold-out input in the benchmark. Both inputs share one document, and the rules were written with its replies in view. The real run's document is the only other one the change was run on.
- Whether a requirement that names a row says all the row says. A row with three parts that got a question about one of them counts as named.
- The follow-up turn in the same conversation, and `claude-opus-5-5`.
