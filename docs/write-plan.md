# write-plan

Instructions the agent follows: [skills/write-plan/SKILL.md](../skills/write-plan/SKILL.md). This page is for you: when to use it and what to expect.

## Overview

Reads a saved `requirements.md`, explores the codebase, and writes `plan.md`: the approach, split into phases that each merge on their own as one reviewable PR. Each phase lists the `FR` and `NFR` IDs it covers, the code to reuse, the interface and data changes, and a check for each ID that names the input to give and the result to look for.

It plans only requirements that are written. A requirement that waits on an open question is listed as blocked, and the question is never answered here.

## When to use it

Type `/nibirsharif-skills:write-plan` (or `/write-plan` when installed from a clone). The agent never starts this skill on its own.

- Requirements exist and you want to know how to build them in reviewable steps.
- A feature is too big for one PR and you want the cut points chosen from the code, not guessed.

It does not write requirements, the per-phase task list, or code. With no `requirements.md` it replies with one line pointing you to write-spec.

## Output

When saved, a short reply: the path, one line per phase (`Phase 2: title (FR-003, NFR-001)`), then the blocked requirements and open question IDs. The full plan is in `plan.md` beside `requirements.md`. In chat only, the plan itself, starting at `## 1. Approach`. When you pasted the requirements and did not ask for chat only, its last line says so: `Not saved: the requirements were pasted, not read from a file. ...`.

If an open question would change the core approach (an architecture, a data model, a system boundary), it asks that question instead of planning around a guess. The answer belongs in the requirements, through write-spec.

If one requirement alone needs more files than a phase may have, it writes no plan and replies with one line that names the requirement and sends you to write-spec to split it. It never spreads a requirement over several phases.

Phase size is limited by `plan_max_requirements_per_phase` (default 8) and `plan_max_files_per_phase` (default 10); see [the config](../README.md#configuration).

## FAQ

**My requirements are one feature of several. What changes?** When write-spec split a large document, `features.md` beside the feature folders says which features this one needs. The plan builds nothing those deliver and its Approach ends by naming them: ``Builds on `foundation` and `loans`.`` A requirement that says `shall meet foundation/NFR-002` is planned by that sentence in the foundation's file.


**Do I need `spec_output_dir`?** No, but without it each step has to learn where the files are. When write-spec saved to a path you gave, or you named a path earlier in the same conversation, write-plan uses that folder and saves `plan.md` there; write-tasks, implement-task, verify-spec, and build-phase do the same. In a new conversation, or after you move the folder, they ask `Where is requirements.md?` (or `plan.md`, or `tasks.md`) instead of searching the project. Set `spec_output_dir` to skip the question.

**Where does a deadline requirement go?** An `NFR` goes in the phase of the `FR` it constrains, because that phase must meet the threshold. It gets its own later phase only when it can be met afterwards without changing behaviour, such as performance tuning.

**A requirement I added later is not in the plan.** Run it again. It extends `plan.md` and keeps phase numbers. If a new requirement could join a phase, it asks which phases have already merged before placing it. The rules are in [updating.md](../skills/write-plan/references/updating.md).

**There is no codebase yet.** It plans from the requirements alone and says so in the first sentence of the Approach. There are no files to count, so each Size is a rough guess and the requirement limit alone decides the phases.

**It cut more phases than I expected.** The limits decide the count: it cuts the fewest phases that fit them and merges neighbours that fit as one. So 29 requirements at 8 a phase are at least 4 phases, however small each requirement is. For a spec of many small requirements, raise `plan_max_requirements_per_phase`, together with `tasks_max_per_phase` so that write-tasks does not send the larger phases back.

## Verifying results

- Every written requirement is in exactly one phase.
- No phase is over the limits, and each phase could merge without the next.
- Reused code and files named in the plan exist in the repository.
- Blocked requirements name the question they wait on.

Each phase is meant to be one PR: [implement-task](implement-task.md) builds it on its own `<feature>/phase-<n>` branch.

## Related skills

Middle of the chain: [write-spec](write-spec.md) → **write-plan** → [write-tasks](write-tasks.md). Fix a plan or a phase that is too big here, not in write-tasks: it stops and sends an oversized phase back.
