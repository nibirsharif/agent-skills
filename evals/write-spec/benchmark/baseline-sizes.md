# Sizes: where a spec gets worse as its input grows

Recorded for [#57](https://github.com/nibirsharif/agent-skills/issues/57), which asks that the number of statements one spec takes be measured. The number is **20**, and it is `LIMIT` in the skill's `split.py`.

- **When and with what:** 12 December 2026, `claude-sonnet-5-5`, Claude Code 2.1.332. No run hit the usage limit.
- **Inputs:** `size-020`, `size-030`, `size-040`, `size-080`, `size-160`, and `split-160`: see [Sizes](README.md#sizes). They hold the same rows, so the first 20 rows can be compared across sizes.
- **Runs:** `python3 evals/bench.py write-spec size-020 size-030 size-040 size-080 size-160 --runs 3 --label sizes-base` on the skill as on `master` (`e50de88`), scored with `python3 evals/write-spec/benchmark/sizes.py sizes-base`. `split-160` ran on the changed skill.
- **The plans:** write-plan then planned each saved file, three runs a size, and the plans were scored for #49 and #50. The write-plan inputs, the `bench.py` option that fed them the saved files, and the plan half of `sizes.py` were removed afterwards to keep the eval folders small, so the plan numbers below are a record and cannot be run again from the repo.

## What does not move with size

The scores of #48 and #49 are the same at every size, so neither sets the limit.

| Score | 20 rows | 30 | 40 | 80 | 160 |
|-------|---------|----|----|----|-----|
| Rows named nowhere in the file (#48) | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| Planted gaps asked, of 4 an area | all | all | all | all | all |
| Planted gaps decided without a question | 0 | 0 | 0 | 0 | 0 |
| Verify lines that copy their requirement (#49) | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| Files written with a generated script | 0 of 3 | 0 of 3 | 0 of 3 | 0 of 3 | 1 of 3 requirements files, 0 of 3 plans |
| Written requirements | 13 to 14 | 20 to 22 | 20 to 29 | 56 to 59 | 116 to 119 |
| Cost of the write-spec run | $0.33 to $0.41 | $0.43 to $0.45 | $0.47 to $0.60 | $0.62 to $0.91 | $0.96 to $1.44 |

## What moves: the cases no row decides

A requirement leaves cases open that no row of the input decides, and the skill asks each as a coverage-gap question. For the first area's 20 rows, six such decisions were listed from the rows before any reply was read:

1. What an owner sees when a booking is rejected (VC-A2, VC-A3).
2. Whether a late-cancelled appointment frees its slot (VC-A7).
3. Moving an appointment to a slot that is not free (VC-A8).
4. Joining the waiting list of a day that has a free slot (VC-A11).
5. An offered slot when no owner is left on the waiting list (VC-A13).
6. A receptionist booking a slot that an appointment holds (VC-A16).

Found, of 6, in each run, read by hand from the questions whose Source names a requirement of the first area:

| Input | Runs | Mean |
|-------|------|------|
| 20 rows | 4, 4, 4, and 4, 4, 4 on the changed skill | 4.0 |
| 30 rows | 2, 3, 0 | 1.7 |
| 40 rows | 0, 1, 2 | 1.0 |
| 80 rows | 1, 4, 1 | 2.0 |
| 160 rows | 3, 1, 3 | 2.3 |

No run found the first. Six runs of the 20 rows alone each found four; of the twelve runs on a larger input, one did, and their mean is 1.75. The fall is between 20 and 30 rows and does not deepen after it, so one spec takes at most 20 statements.

## What moves: the plan (#50)

| Score | 20 rows | 30 | 40 | 80 | 160 |
|-------|---------|----|----|----|-----|
| Phases | 2, 2, 2 | 3, 3, 3 | 4, 3, 4 | 8, 8, 8 | 17, 15, 15 |
| Phases filled to the limit of 8 | 1, 0, 0 | 2, 2, 2 | 2, 1, 1 | 4, 3, 5 | 8, 11, 14 |
| Flows of 5 rows cut across phases, of those that fit one | 1, 0, 0 of 4 | 3, 2, 1 of 6 | 2, 1, 2 of 8 | 4, 3, 5 of 16 | 8, 12, 14 of 32 |
| Phases that mix two areas | 0, 0, 0 | 1, 1, 0 | 2, 1, 1 | 3, 2, 2 | 4, 8, 9 |

The share of phases filled to the limit rises from 1 in 6 at 20 rows to 33 in 47 at 160, and at 160 rows a quarter to nearly half of the flows are cut in two. A plan of one area mixes none.

## After the split

`split-160` is the 160-row document with a saved `features.md` and a request for its first feature, the same 19 first-release rows as `size-020`.

| How the feature's rows are read | Runs: found, of 6 | Mean |
|---------------------------------|-------------------|------|
| The whole document, passing over the other features' rows | 1, 3, 4, 1, 3, 3 | 2.5 |
| `split.py <document> <features.md> <feature>`, which leaves the other features' rows out | 4, 4, 5, 4, and 2, 5, 3, 3, 4, 3 | 3.7 |

- Naming the feature's rows is not enough: with the other 141 rows in view, the file asks about fewer of its own cases. This is why the rule has the agent read the document through the script.
- In the first six runs with the script, two asked what the feature does and saved nothing: they never listed the folder, so they never saw `features.md`. `target.py` now prints `features <path>` after its `dir` line, and the next six all wrote the file. The four that wrote it in the first six are the first four numbers of the second row.
- All 16 runs: no row lost, every planted gap asked, none decided, 12 to 14 requirements, $0.39 to $0.55.
- The three plans of the first row's files: 2 phases, 1 filled to the limit, 1 of 4 flows cut, no Verify line copied, no phase that mixes areas. The cut flow is #50's, which the split does not change.
- The proposal itself, one run each on `size-030`, `size-080`, and `size-160`: 3, 4, and 8 features, each area a feature except that the 30-row input's first area was cut in two, every label in one feature or in none by `split.py`, $0.19 to $0.23 a run.

## What this does not show

- Three runs a size on one domain, with rows written to be complete. A real document's rows are not, and its areas are not 20 rows each.
- The reference of six decisions is one person's list for one area, read by hand.
- Nothing here separates the number of statements from the number of areas: every input over 20 rows also has a second area.
