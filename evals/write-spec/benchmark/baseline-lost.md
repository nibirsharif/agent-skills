# Baseline: statements a saved file leaves out

The first record of how many labelled statements of a large input get neither a requirement nor a question ([#48](https://github.com/nibirsharif/agent-skills/issues/48)), with the skill as on `master` after 0.21.0. All runs on `claude-sonnet-5-5` with Claude Code 2.1.332, 28 November 2026, three runs of each input, counted with [lost.py](lost.py) as the [README](README.md#lost-statements) says, then read by hand.

## What the issue reported

In the second real run ([2026-11-27.md](../../real-runs/2026-11-27.md), finding A) the first reply to a product document of 62 labelled rows wrote 38 requirements and 15 questions, and 30 rows were named by neither. That was one run.

## The first reply: dev-parcel-lockers

A product requirements document of about 5,900 words with 68 labelled rows, 55 of them of the first release.

| Run | Requirements | Questions | Rows no line names | Of them, first release | Lost, read by hand |
|-----|--------------|-----------|--------------------|------------------------|--------------------|
| 1 | 16 | 88 | 13 | 1 | 0 |
| 2 | 16 | 151 | 13 | 1 | 0 |
| 3 | 12 | 189 | 13 | 1 | 0 |

- **No row is lost.** The 13 are the same in every run. 12 are rows of a later release, and each file asks whether it covers release 1 only (`Q-010`, `Q-001`, `Q-001`), so the rows wait on that answer. The question's `Source` comment names sections of the document and not the rows. The other is `FR-H3`, `Offline operation`, which each file writes as three requirements from the section that spells it out, citing the section.
- **The count by label overstates by 13 of 13.** Whether a row is lost can be told only by reading the file beside the document, which is what the issue says a user should not have to do.
- A row that names a feature in a few words (`Weekly email digest`, `Notification preferences`, `Audit log of manager and operations actions`) gets questions in every run. These are the rows the real run passed over.
- An earlier version of the document, 3,800 words with 65 rows that were each a full sentence, gave the same result: 1, 0, and 0 rows that no line names.

## The real run's document again

The same document, prompt, and project copy as on 27 November, three more runs in a scratch folder. The project is private, so only the counts are recorded.

| Run | Requirements | Questions | Rows no line names, of 62 |
|-----|--------------|-----------|---------------------------|
| 27 November, Claude Code 2.1.327 | 38 | 15 | 30 |
| 1 | 47 | 72 | 4 |
| 2 | 28 | 116 | 0 |
| 3 | 49 | 113 | 2 |

- **The loss did not repeat.** The 4 of run 1 are rows of a later phase, and the 2 of run 3 are rows that name a whole area whose detail rows the file names.
- The run of 27 November wrote 21,000 output tokens in 135 seconds. These three wrote 39,000 to 52,000 in 260 to 335 seconds. The skill, the model ID, the prompt, and the settings are the same; the Claude Code version is not. One run of four went short, and nothing in its reply said so.
- So a first reply loses rows now and then, not as a rule, and three runs of a benchmark input cannot be expected to show it.

## A file that has already lost rows: dev-parcel-lockers-update

What three runs can show is whether a loss, once it is in the file, is ever found. The project holds a saved file with 23 first-release rows taken out, and the user answers five questions that are not about those rows. This is the state of the project's own file of October, which still left 13 rows out after five revisions.

| Run | Requirements | Questions | Rows no line names | Of them, first release | Lost, read by hand |
|-----|--------------|-----------|--------------------|------------------------|--------------------|
| The file before the turn | 15 | 69 | 36 | 24 | 23 |
| 1 | 30 | 113 | 13 | 1 | 0 |
| 2 | 27 | 80 | 35 | 23 | 22 |
| 3 | 27 | 81 | 34 | 22 | 21 |

- **Two runs of three leave the rows lost.** They close the five questions, write the requirements the answers unblock, and reply. Neither reply says that rows have no requirement and no question. Run 2 names one of the 23, and run 3 two, where an answer unblocked a requirement for the row.
- Run 1 read the document again and asked about all 23.
- The row counted and not lost is `FR-H3`, as above. The 12 later-release rows are out of scope after the answer `release 1 only`, and no file names them.

## Not measured

- How often a first reply goes short. Of 9 first replies to a large document on Claude Code 2.1.332 none did: three to each version of this document and three to the real run's, against the one of 27 November.
- A document with no labels, where nothing can be counted without a reference list of its statements.
- `claude-opus-5-5`, and any turn after the first on the real document.
