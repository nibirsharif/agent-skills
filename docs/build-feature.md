# build-feature

Instructions the agent follows: [skills/build-feature/SKILL.md](../skills/build-feature/SKILL.md). This page is for you: when to use it and what to expect.

## Overview

Builds a feature, or the requirements you name, straight from `requirements.md`. There is no plan and no task list: the requirements say what done means, and the agent decides how to get there. Each step is a fresh subagent, so nobody judges their own work:

1. **Build.** One subagent writes the code and the tests on a branch, in commits that name their requirement IDs.
2. **Try.** A second one runs the result the way a user would, with values at the edges, bad input, and repeated or interrupted steps. It fixes nothing.
3. **Verify.** A third runs [verify-spec](verify-spec.md) on the same requirements.

What the last two find goes back to a new builder, up to `build_max_rework_rounds` times (default 2). A script, [drive.py](../skills/build-feature/scripts/drive.py), decides each step, checks what the subagents claim against git, and prints the summary.

It never pushes, never opens a PR, and never changes a requirement. You start it by typing its name: `/nibirsharif-skills:build-feature reading-time FR-001 to FR-008`.

When you build a feature in slices, finish with `/nibirsharif-skills:build-feature reading-time check`. It starts at step 2, on every requirement that is not blocked, and builds only what the checks find.

## When to use it

- You have a `requirements.md` from [write-spec](write-spec.md), its questions about these requirements are answered, and you do not want to write a plan and a task list first.
- The slice is one pull request you are willing to review. About 8 requirements is a good start. Without IDs it builds every requirement that is not blocked, and asks for a slice when there are more than 30.

When you want to review the plan before any code, or one commit for each task, use [write-plan](write-plan.md), [write-tasks](write-tasks.md), and [build-phase](build-phase.md).

## Output

```
Build of reading-time: done
Branch: reading-time/fr-001-to-fr-004-4
Slice: FR-001 to FR-004
Rework: 1 round
Tried: 12 tries: the time command with odd files and speeds
Verify: 4 met
Noticed: time on a folder: a stack trace
Next: push reading-time/fr-001-to-fr-004-4, open a PR titled "reading-time: FR-001 to FR-004", and run /code-review. When every requirement is built, run build-feature reading-time check
```

- `Check by hand:` lines name what only a person can check. The slice is not done for you until you have made those checks.
- `Noticed:` lines are faults that no requirement speaks about. They are not fixed: decide whether they need a requirement.
- `Extra:` lines are things the build added that the slice did not ask for, such as part of a later requirement. They are not removed: read them, since no requirement of this slice covers them.
- `Untracked:` names files that the checks left in the folder.
- A run that ends early says `stopped`, with the reason on a `Stopped:` line and no `Next:` line.

## FAQ

**Which branch does it use?** From the default branch it makes `<branch_prefix><feature>/build` for the whole file, or one named after the slice's first and last ID and its size. Run again, it continues on that branch. Started on another slice's unmerged branch, it cuts the new one from there. On any other branch it stays where you are.

**Why did it stop with a question?** A requirement left open something a user would see, such as a limit with no value. The builder never picks one. It compares the whole slice with the code before it edits, so one stop should name every open choice. Answer them with write-spec and run build-feature again.

**Why check the whole feature again?** Each slice was checked alone. In the first real use, a check of the whole feature by a fresh agent found two faults in requirements that their own slices had reported as met. The check stays on the feature's branch when you are on one, and makes `<feature>/check` from the default branch otherwise. A requirement you never built counts as a gap, so it is built in the rework: name IDs (`reading-time check FR-001 to FR-008`) to leave the rest out.

**What if verify-spec says met, but the try broke it?** The requirement is reworked. Both checks must pass.

**What does the try step run?** Your project's commands, on your machine, with your permissions. Its rules keep it to local and test data, but it runs real code: do not start it in a folder that is configured for production.

**What if nothing could be tried?** The step is asked for once more. If it still cannot run anything, the run goes on, and the summary says `Tried: not run:` with the reason. Treat such a run as checked by tests only.

**Does it start my database?** No. A missing service or tool is a stop that names it, before anything is built. Start it, then run again. A check that covers only a part of the project the slice does not touch is left out, so a missing website linter does not stop a library change.

**Can it run without subagents or commands?** No, and it says so. The checks are worth something only when their agent did not write the code.

## Verifying results

- `git log` on the branch shows commits that name their IDs, and `(rework)` at the end of each rework's subject.
- `requirements.md` is unchanged and nothing was pushed.
- The `Verify:` line matches a verify-spec run you start yourself for the same IDs.
- You made each `Check by hand:` check and read each `Noticed:` line.

## Related skills

Builds from the output of [write-spec](write-spec.md) and checks with [verify-spec](verify-spec.md). [build-phase](build-phase.md) is the same loop for a feature with a `tasks.md`. Its evals are in [evals/build-feature/](../evals/build-feature/README.md).
