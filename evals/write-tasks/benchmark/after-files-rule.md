# After a task's Files hold what builds its item

The change for [#51](https://github.com/nibirsharif/agent-skills/issues/51): a task's Files are all it takes to build what its title and Covers name, and a table, a column, or a database role has its migration there. An Interface and data item whose files do not fit the limit beside the behaviour that uses it is a task of its own, before that one. The issue asks that the benchmark's size, coverage, and order do not move.

Three runs of each input on each wording, `claude-sonnet-5-5` (Claude Code 2.1.332), 4 December 2026. "Before" is the skill as on `master` at 12e9d8d, run in the same batch, because the last record, [after-event-tasks.md](after-event-tasks.md), was made on Claude Code 2.1.327.

## Size

| Input | Requirements | Build tasks before | Build tasks after |
|-------|--------------|--------------------|-------------------|
| dev-note-tags | 5 | 3, 3, 3 | 3, 3, 3 |
| dev-table-booking | 12 | 16, 14, 15 | 14, 15, 15 |
| **dev total, three runs** | 51 | 54 | 53 |
| hold-backup-verify | 6 | 4, 4, 5 | 4, 4, 4 |
| hold-parking-permits | 11 | 14, 14, 14 | 14, 14, 14 |
| **hold total, three runs** | 51 | 55 | 54 |
| **Total, three runs** | 102 | 109 | 107 |
| **Build tasks for each requirement** | | 1.07 | 1.05 |

- The last record has 105 build tasks, 1.03 for each requirement. One input's count differs by up to three between runs, so 107 and 109 are the same size as each other and as 105.
- A build task covers two or more IDs in 45 of 107 tasks after, against 41 of 109 before and 43 of 105 in the last record.
- No build task has more than 3 files on either wording, counting each path and each `new:` entry. A build task has 2.45 files after, against 2.36.

## Coverage and order

| | Before | After | The last record |
|---|---|---|---|
| Coverage, by `size.py` | 102 of 102 | 102 of 102 | 102 of 102 |
| Order, by hand | 17, 16, 17 (50 of 51) | 16, 16, 16 (48 of 51) | 16, 16, 16 (48 of 51) |

- **Coverage** is unchanged: every ID has a build task in all 24 replies.
- **Order** is unchanged, though the three runs differ by two items. Both are dev-table-booking `O6`, which holds in 2 of 3 runs before and none after. It is one of the two items the rules do not decide ([after-shorter-rules.md](after-shorter-rules.md)): it fails when the `no_show` status is built first with FR-009's check, before the job that marks a no-show. Six more runs of that input on each wording gave 1 of 6 before and 3 of 6 after, so `O6` holds in 3 of 9 runs on each. Every other item holds in every reply of both wordings, hold-backup-verify `O3` too, which held in 1 of 3 and 0 of 3 in the last record.

## What the change does to these replies

- **Migrations were already there.** In the three scored runs a Files list names a migration in 24 build tasks before and 23 after, all in the two pasted plans, which have stores. The change added none. dev-table-booking's `no_show` status has a migration in its task's Files in 9 of 9 runs before and 7 of 9 after; the other two write it as a new value of the booking status. A status is not one of the three things the new sentence names (a table, a column, a database role), and with no codebase the plan does not say how the status is stored.
- **An item joins the behaviour that uses it more often.** dev-table-booking's tables store is one task with the endpoint that defines a table in 9 of 9 runs after, against 4 of 9 before (3 of 3 and 1 of 3 in the three scored runs, then 6 of 6 and 3 of 6). The new sentence says when an item is a task of its own, and is read the other way too: an item whose files fit goes in the task of its behaviour. The six extra runs of that input have 86 build tasks after, against 90.

## Not measured

- The other columns: one behaviour, checks runnable, manual right, and files right were not scored by hand for these runs. The issue asks for size, coverage, and order.
- The fault itself. No benchmark input has a database role. The eval case written for it is in the [suite's record](../README.md).
