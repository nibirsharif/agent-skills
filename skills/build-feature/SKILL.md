---
name: build-feature
description: Build a feature, or the requirements you name, straight from its requirements.md, with no plan or task list. A fresh subagent builds on a branch with tests, a second one runs the result and tries to break it, and a third runs verify-spec. What they find goes back to be reworked, up to a round limit. Stops with a branch ready for you to push and review, and stops with the reason when a requirement leaves a choice open. Never pushes, never opens a PR, never changes the requirements. Run it by typing its name, with the feature and optionally the IDs (FR-001 to FR-008), or with the word check to test a feature that was built in slices.
disable-model-invocation: true
---

# Build Feature

Take requirements of one feature from `requirements.md` to a checked branch. You build, try, and verify nothing yourself: [scripts/drive.py](scripts/drive.py) decides every step, you start the subagent it asks for and hand it the reply.

## Reply contract

Your last message is what the script printed after `reply`, copied whole as plain text, and nothing else: a summary that starts with `Build of`, or one question. No sentence before it, nothing after it, no code fence.

- `Build of <feature>: done` or `Build of <feature>: stopped`
- `Branch: <branch>`
- `Slice: <IDs>`
- `Rework: <n> rounds`
- `Tried: <what was run>`, or `Tried: not run: <reason>`
- `Verify: <tally>`, or `Verify: not run`
- `Check by hand: <ID>: <check>`, one line for each requirement only a person can check
- `Noticed: <what happened>`, one line for each fault that no requirement covers
- `Extra: <what>`, one line for each thing built that the slice did not ask for
- `Untracked: <paths>`, when the checks left files behind
- `Stopped: <reason>`, only when stopped
- `Next: push <branch>, open a PR titled "<feature>: <IDs>", and run /code-review`, only when done; for a slice it also names the check of the whole feature, and a check that changed nothing says so

## Scope

This skill only schedules work. It never edits a file of the project, never pushes, merges, or opens a PR, and never answers an open question. It needs an agent that can run commands and start subagents.

## Workflow

Write no text between tool calls but the line `finish` asks for.

1. **Start.** With the project as the current directory, run the script by its full path before any other command:

   ```
   python3 <this skill folder>/scripts/drive.py start [--feature <name> | --path <requirements.md>] [--ids '<IDs>'] [--check]
   ```

   Give `--feature` when the user names a feature, `--path` when they name a file, and `--ids` when they name requirements, in their words (`FR-001 to FR-008, NFR-002`), and `--check` when they ask to check the feature, not to build it (`reading-time check`). Run it with neither only when the user typed nothing after the skill's name: a lone word there is the feature. When you cannot run commands, reply `build-feature needs an agent that can run commands.` and end.
2. **Do what it prints:**
   - `agent`: start one subagent with the Agent tool (general-purpose, never in the background, never two at once). Its prompt is exactly the text between `<<<` and `>>>`. When you have no tool that starts a subagent, or it is refused, run the script's `no-subagents` command, `python3 <script> no-subagents --state <file>`, instead. Never do the subagent's work yourself.
   - `finish`: the run is over. Write the line after `say` as text, and in the same message run the command after `then`. It prints `reply`.
   - `reply`: go to step 4.
   - `ask-again`: the reply was not saved. Do step 3 again.
3. **Hand back the reply.** With your file-writing tool, write the subagent's reply, every line as it came back, to the path after `save`. Never shorten or correct it. Then run the command after `then`, and go to step 2.
4. **Reply** with the lines after `reply`. The first words of your message are the first words of those lines.
