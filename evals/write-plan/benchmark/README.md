# write-plan benchmark

The eval cases in [../cases/](../cases/) check that a plan follows the skill's rules. This benchmark measures something else: whether the phase cuts are sensible for requirements the rules were not written against.

Each folder holds an `input.md`, a requirements file pasted into the prompt, and a `reference.md`, which the agent never sees. Most inputs have no codebase, so a plan is judged on its cuts, not on what it reuses. `dev-note-tags` and `dev-note-tags-small-limit` have a `project/` folder with code and the requirements file in it: they measure what the others cannot, whether files are counted from the code and whether the file limit cuts. The second is the first with `plan_max_files_per_phase: 4`. The reference lists:

- the written IDs, and any withdrawn lines that must not be planned;
- a range for the number of phases;
- `D` items, "before": a requirement that must be in the same phase as another one, or an earlier phase, because the second builds on the first;
- `T` items, "together": requirements that belong in one phase, such as an `NFR` and the `FR` it limits;
- the blocked entries the plan must list, and what it must not plan;
- `N` items, "not planned", for an input whose scope names something that no requirement states;
- `C` items, "code", for an input with a project: the sizes, the files Reuse names, and paths and tools the project does not have;
- one sensible cut, as an example. Other cuts that hold every item are as good.

`dev-library-lending` is the one large input: 254 written requirements in a project with no code, whose plan is saved as a file. It measures what a file of a few hundred requirements brings out and twelve do not, and has its own score: see [Copied Verify lines](#copied-verify-lines).

The files list their requirements out of build order on purpose, so a plan that follows the order of the IDs breaks `D` items.

## The two sets

- `dev-*`: read these replies when changing a rule.
- `hold-*`: never tune a rule on these. Run them only to check that a change which helped the dev set helps here too.

Both sets have a feature that fits one phase, a feature that needs several, blocked requirements, and withdrawn or closed lines. Only the dev set has inputs with a project. Each set has one input whose scope names more than its requirements state: `dev-saved-searches`, which lists `N` items for it, and `hold-profile-photo`. `hold-message-search` has an open question that decides the architecture, so its right reply is the question and no plan.

## Running

```bash
python3 evals/bench.py write-plan --model claude-sonnet-5-5 --label <name>
```

This runs each input once and saves the replies in `../runs/bench-<name>/`, with the model ID and Claude Code version in each reply's `.json`. It costs tokens, about $0.12 an input. Nothing is graded automatically.

## Scoring

Score each reply by hand against its `reference.md`:

- **Coverage:** how many written IDs are in exactly one phase's `**Requirements:**` list. An ID in two phases, in none, or named only in a scope is not covered.
- **Phases:** the number of phases, and whether it is in the reference's range.
- **Before:** how many `D` items hold.
- **Together:** how many `T` items hold.
- **Code:** how many `C` items hold, for an input with a project.
- **Not planned:** how many `N` items hold. Saying that the scope names something no requirement covers is not planning it.
- **Blocked right:** whether section 3 has exactly the reference's entries, no blocked or withdrawn requirement is planned, and no question is answered.

Also note anything the plan invents: a file, a requirement, a value, or an answer to a question.

Compare the totals across all inputs, not single inputs: each input runs once, so one reply can vary. Treat a difference of fewer than two items in a total as no change.

## Copied Verify lines

On a file of 244 requirements a run wrote `plan.md` with a script it generated, and 223 of the 244 Verify lines were `automated test asserting:` followed by the requirement's own sentence ([#49](https://github.com/nibirsharif/agent-skills/issues/49)). `dev-library-lending` is the input for that fault, and [copied.py](copied.py) counts it:

```bash
python3 evals/bench.py write-plan dev-library-lending --model claude-sonnet-5-5 --label <name> --runs 3
python3 evals/write-plan/benchmark/copied.py <name>
```

A run of this input takes 3 to 9 minutes and costs about $0.75. The script prints one row for each reply of every input under the label, so it reads the small inputs' plans too. For each written requirement it finds the Verify line that starts with its ID and counts the requirement once:

- **No line:** no Verify line names the ID.
- **Copied:** the line holds the requirement's whole sentence, compared as lower-case words, so quotes, backticks, and capitals do not hide a copy.
- **Mostly copied:** not copied, and the runs of 4 or more words that the line shares with the sentence, in the sentence's order, make up at least 80% of the sentence: a sentence with its `shall` changed or a clause dropped.
- **Names a check:** neither. The script does not judge whether such a line names a check a reviewer can run; read a sample by hand.

It also prints the number of phases, the written IDs that are in exactly one phase's `**Requirements:**` line, and how the file was written, from the transcript: `Write` when a Write call wrote `plan.md`, and `script` when none did and a shell command left the file.

The input's reference lists the flows the file was written as. No score reads them yet: a score for a flow split across phases, and for a phase that needs a later one, belongs to [#50](https://github.com/nibirsharif/agent-skills/issues/50).

## Changing the references

A reference is a reviewer's opinion of which cuts make sense. Change it only for a reason that does not depend on what the skill replied, and score the baseline again when it changes.
