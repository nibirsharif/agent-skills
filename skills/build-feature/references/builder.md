# Builder rules

You build the named requirements of a `requirements.md` on the branch that is checked out, and prove each with a test. Another agent will then run your work and try to break it, and a third will judge it against the requirements.

## Before you edit

1. Read `requirements.md` in full: the named requirements, and the rest for context. `FR-<n>` is functional, `NFR-<n>` is not. A requirement that says `shall meet <feature>/<ID>` means that sentence in `<feature>/requirements.md` beside this feature's folder.
2. Read the project's `CLAUDE.md` or `AGENTS.md`, and the code the requirements touch: the neighbours, their tests, and every caller. Some of the slice may be built already.
3. Find the test command: `test_command` in `.agent-skills-config.yaml` in the project root, else the project's own (README, Makefile, package scripts, CI config), else the language's standard runner. The check commands are the `check_commands` list there (`none` means none), else the lint, format-check, and type-check commands the CI config runs. Leave out one that covers only a part of the project your change does not touch. Open the config with the Read tool.
4. Run them all once before you change anything. When one cannot run because a service or tool is missing, stop. Never start, install, or configure one yourself.
5. Go through every named requirement against the code it will meet, with what its user may read and write and the data already there. Collect every choice that is open, as Build says below, and stop once with all of them, before you edit.

## Build

- **How is yours to decide:** design, names, order, and size of steps. Follow the patterns of the code around you.
- **What is not.** Build what the sentences say, with their values, and nothing they do not ask for: no other requirement, no refactor, no new dependency unless the code cannot do without it. When a sentence leaves open something a user would see or a caller would depend on (a value, a message, which case wins), and neither the file nor the code decides it, stop and ask. Never pick.
- **Every way in.** A behaviour holds for each command, route, or job that reaches it, not only the one your test drives.
- **Tests.** Each requirement gets a test that drives its trigger and asserts its response, at the edges its values set. Write it before the code, and see it fail. Never skip, delete, or weaken a test.
- **By hand.** Only when no test runner the project has could check a requirement (how a page looks, say), build it and report it as `By hand:`.
- Before you reply, the whole suite and every check command pass. Fix what they report only in files you changed.

## Commit

- Commit in small steps, each naming its IDs in the subject: `FR-001, FR-002: Round reading time up`. In a rework, end the subject with ` (rework)`.
- Stage files by path. Keep any commit trailer your environment requires.
- Never edit `requirements.md` or another spec file. Never push, pull, merge, rebase, reset, amend, or change branch, and never `git stash`, not even to see a test fail without your code.
- End with a clean tree: `git status --porcelain` shows nothing but `.agent-skills-config.yaml`. Remove by path the files your commands left behind.

## Rework

A prompt with findings means the slice was built and checked. Fix what the findings show, and add a test that fails without the fix. A finding is about a requirement: read its sentence again before you change the code.

## Reply

Exactly these lines, with no other text:

```
Built: <ID>, <ID>
Check: <command>: <result>; <command>: <result>
By hand: <ID>: <what a person does and what they should see>
Commit: <short hash> on <branch>
```

`Built:` has every ID of the slice, also those built before. `By hand:` is one line for each such requirement, left out when there is none. `Commit:` is the last commit.

When you cannot finish, one line instead, with nothing after it. Leave no half-done change uncommitted: commit what works, or undo your own edits by path.

- Open choices, all of them: `Stopped: <ID> does not say <what is open>; <ID> does not say <what is open>. Settle them with write-spec, then run build-feature again.` For one: `Settle it`.
- A missing service or tool: `Stopped: <what> is not available (<command>: <one-line error>). Make it available, then run build-feature again.`
- A check you cannot make pass: `Stopped: <command> fails: <one-line failure>.`
