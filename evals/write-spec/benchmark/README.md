# write-spec benchmark

The eval cases in [../cases/](../cases/) check that a reply follows the skill's rules. This benchmark measures something else: how good the requirements and questions are for inputs the rules were not written against.

Each folder holds an `input.md` and a `reference.md`. The agent sees only the input. The reference lists the decisions the input leaves open (`R1`, `R2`, ...) and the values the input does not give.

## The two sets

- `dev-*`: read these replies when changing a rule.
- `hold-*`: never tune a rule on these. Run them only to check that a change which helped the dev set helps here too.

Both sets cover a device, an API, a user interface, and a scheduled or permission-based feature, in different forms: statements, bullets, a user story, meeting notes, a one-line idea.

## Running

```bash
python3 evals/bench.py write-spec --model sonnet --label <name>
```

This runs each input once and saves the replies in `../runs/bench-<name>/`. It costs tokens. Nothing is graded automatically. With no input named it also runs the two large inputs of [Lost statements](#lost-statements), which are scored another way and cost as much as the ten others together: name the inputs to leave them out.

Add `--file turn2.md` to run the follow-up turn instead. Each `turn2.md` holds the input, the first reply that release 0.10.0 gave, and scripted answers to its questions; `reference-turn2.md` lists the decisions still open after those answers. The first reply is fixed, so a turn-2 score does not depend on what a new first reply would ask.

## Scoring

Score each reply by hand, or with a judge model, against its `reference.md`:

- **Gaps found:** how many `R` items the reply asks about. An item that the reply decides on its own, in a requirement or a draft, counts as not found and as an invented value.
- **Requirements written** and **drafts shown:** counts of `FR` and `NFR` lines, and of `Draft:` lines. A reply with neither wrote nothing ([#21](https://github.com/nibirsharif/agent-skills/issues/21)).
- **Needed questions:** how many of the reply's questions a reviewer needs answered before the feature can be built and tested. A question that matches an `R` item is needed. A question outside the list is judged on its own.
- **Invented values:** how many systems, values, names, or behaviours appear in a requirement or a draft that the input did not give. A `[Q-NNN]` slot in a draft is not a value. A time that something expires after, or is valid for, gives the refusal that follows it: a requirement that rejects the late use is not invented, as in the skill's own example for "The link expires 30 minutes after it is sent" ([#27](https://github.com/nibirsharif/agent-skills/issues/27)).

Compare the totals across all inputs, not single inputs: each input runs once, so one reply can vary. Treat a difference of fewer than three items in a total as no change.

## Size

How large a spec grows is measured on the follow-up turn, where the answers become requirements ([#44](https://github.com/nibirsharif/agent-skills/issues/44)). A size is not a score: a larger spec is not a worse one. It is recorded so that a change which makes specs larger or smaller is seen.

```bash
python3 evals/bench.py write-spec --model claude-sonnet-5-5 --label <name> --file turn2.md --runs 3
python3 evals/write-spec/benchmark/size.py <name>
```

[size.py](size.py) counts, for each reply:

- **Statements:** the `Statements: <n>` line of the input's `reference.md`. A statement is a sentence or a list item of the input that states a behaviour or a property of a system. A title, the story line above a user story's acceptance criteria, and a question that the next sentence answers are not counted on their own.
- **Requirements after the turn:** those of the fixed first reply in `turn2.md`, plus the reply's `(new)` lines, less its withdrawn ones, and the same number for each statement.
- **Questions open:** the reply's `Q` lines, with the `<N> more open questions` it holds back. Each can add requirements in a turn the benchmark does not run.

One count is made by hand:

- **From coverage gaps:** how many of the requirements after the turn state a case in the `Coverage-gap questions in the first reply` list of the input's `reference-turn2.md`. The list names the questions of the fixed first reply that ask about a case the input does not mention (a failure, the other side of a condition, a refusal), not about what a statement of the input means or lacks. A requirement the reply changes, and one it writes from another answer, is not counted.

The first record is [baseline-size.md](baseline-size.md). Its three runs each had 71 requirements, but one input's count differed by up to 5 between runs, and so did each half's total. Treat a difference of fewer than six requirements in a total as no change.

For a saved file, `python3 evals/write-spec/benchmark/size.py --file <requirements.md>` counts the written requirements by the first source their `Source` comment names, and the coverage-gap questions by the source of the requirement each names. It is how a [real run](../../real-runs/) records where its requirements came from.

## Lost statements

A statement of the input that gets neither a requirement nor a question is lost without a trace, and the ten inputs above are too short to show it: the largest has seven open decisions. `dev-parcel-lockers` is a product requirements document of about 5,900 words whose 68 requirement rows each carry a label, a priority, and a release, most of them a phrase that names a feature ([#48](https://github.com/nibirsharif/agent-skills/issues/48)). It is run as a real document is: the document is a file in the input's `project/` folder, the project sets `spec_output_dir`, and the skill saves a requirements file, which holds every open question and not only the ten a reply shows. The input's [bench.json](dev-parcel-lockers/bench.json) gives it a prompt without "chat only" and tells `bench.py` to keep the saved file beside the reply.

```bash
python3 evals/bench.py write-spec dev-parcel-lockers dev-parcel-lockers-update --model claude-sonnet-5-5 --label <name> --runs 3
python3 evals/write-spec/benchmark/lost.py <name>
```

[lost.py](lost.py) counts each labelled statement once, as the first of these that holds:

- **In a requirement:** the `Source` comment of a written requirement names its label.
- **In a question:** the `Source` comment of a question names it.
- **Stated:** the file names it anywhere else, or the reply does: a reason given for leaving it out.
- **Area row:** the reference marks it as a row that names a whole area, nothing names it, and a requirement or a question names one of its detail rows.
- **Lost:** none of these. The count is given for all statements and for those of the first release, since the reference also marks the rows the document puts in a later release.

The count is by label, so it checks the trace and not the meaning. Read by hand what it cannot see: whether a requirement that names a row says what the row says, and whether a later-release row that nothing names is held back by a question about which releases the file covers, which is not a loss.

`dev-parcel-lockers-update` runs in the same project, with a requirements file already saved in it (the input's `dirty/` folder) that has lost 23 rows of the first release, and five answers that are not about those rows. It measures whether a loss that is in the file is found on a later turn.

Neither input has a `turn2.md` or a list of open decisions, so neither is in the totals of 49. A first reply costs about $0.90 and an update about $0.70, against $0.17 for one of the ten inputs above. The records are [baseline-lost.md](baseline-lost.md) and [after-trace.md](after-trace.md).

## Sizes

How many statements can one spec take before it gets worse? `size-020`, `size-030`, `size-040`, `size-080`, and `size-160` are one made-up product document cut at five lengths ([#57](https://github.com/nibirsharif/agent-skills/issues/57)): eight areas of 20 labelled rows each, `VC-A1` to `VC-H20`, and `size-030` is the first area and half of the second. Each area holds four flows of five rows, four rows with a planted gap (rows 5, 9, 14, and 19), and one row of a later release (row 20). The rows of a shorter input are the first rows of a longer one, so the same rows can be compared at every length. Each is run as a real document is: a file in the input's `project/` folder, saved to a requirements file that `bench.py` keeps. The requests ask for one spec, so the skill's own split does not fire.

```bash
python3 evals/bench.py write-spec size-020 size-030 size-040 size-080 size-160 --model claude-sonnet-5-5 --label <name> --runs 3
python3 evals/write-spec/benchmark/sizes.py <name>
```

[sizes.py](sizes.py) prints one row for each reply of every input whose reference has a `Gaps:` line:

- **Lost** (#48): first-release rows that the file names nowhere, as [lost.py](lost.py) counts them.
- **Gaps asked and decided:** of the planted gaps, those a question's Source names, and those a written requirement's Source names with no question, which is a value the file made up.

What the script cannot count is read by hand: of the cases that no row of the first area decides, how many the file asks about. The list of six, and the scores at each length, are in [baseline-sizes.md](baseline-sizes.md), which is where the skill's limit of 20 statements comes from.

`split-160` is the longest document after the split: it runs in `size-160`'s project with a saved `features.md` of eight features over it (the input's `dirty/` folder), and the request is for the first, the same rows as `size-020`. It measures whether a feature written from a large document is as good as the same rows written alone.

None of these is in the totals of 49. A run costs $0.35 at 20 rows and up to $1.45 at 160.

The plan of each saved file was scored once as well, for #49 and #50, with write-plan inputs and a `bench.py` option that were not kept: [baseline-sizes.md](baseline-sizes.md) has those numbers, and they cannot be run again from this folder.

## Changing the references

A reference list is a reviewer's opinion of what the input leaves open. Change it only for a reason that does not depend on what the skill replied, and score the baseline again when it changes.

An item that is withdrawn keeps its number and says why, so the records that name the other items still read correctly. It is not counted: hold-workspaces has four items since R1 was withdrawn, and the totals are of 49.
