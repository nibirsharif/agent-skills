# Splitting a large input

Read this when the input holds more than 20 statements, when a `features.md` sits in the folder the requirements are saved under, or before writing a requirement that names one in another feature's file.

One spec takes at most 20 statements. A larger input is written as several features, each with its own requirements file, and you propose the features before writing any of them.

## Counting

A statement is one row, list item, or sentence of the input that states a behaviour or a property of a system. Headings, summaries, and the descriptions of users, systems, and dates are not statements.

- When the input is a file, run [../scripts/split.py](../scripts/split.py) on it: `python3 <this skill folder>/scripts/split.py <the document>`. `split <n>`: propose a split. `one <n>`: write one spec, as the workflow says. `unlabelled`: the file labels no statements, so count them yourself.
- Count an input pasted in chat yourself, and when you cannot run commands.

Write one spec, with no proposal, when:

- the user asks for one spec, here or in answer to a proposal;
- the request names the rows or the section to write from, and they hold at most 20 statements;
- the target file exists already, so the input adds to one spec;
- `features.md` lists the feature the request names: go to [Writing a feature](#writing-a-feature).

## The proposal

The proposal is the whole reply. Write no requirement, no question about the input, and no file, and do not run `lint.py` on it.

```
`docs/product-requirements.md` holds 62 statements, more than one spec takes. Proposed features, in build order:

- `foundation`: PR-01 to PR-06, PR-58. Staff sign in, and each clinic sees only its own records.
- `appointments`: PR-07 to PR-24. An owner books, moves, and cancels an appointment. Needs `foundation`.
- `check-in`: PR-25 to PR-41. A pet is checked in and waits to be called. Needs `foundation`, `appointments`.

In no feature: PR-42, PR-61 (release 2).

Which feature should I write first, or what should change in the split?
```

- The first line names the input (`The input` for one pasted in chat) and its count.
- One line a feature: its kebab-case name in backticks, the statements it takes, one sentence saying what a user can do once it is built, and `Needs` with the features it relies on, each earlier in the list. Leave `Needs` out when there are none.
- Name the statements by the input's labels, a run as `PR-07 to PR-24` with both ends in full. For an input with no labels, name its sections or headings.
- `In no feature:` lists only the statements the input puts outside what is built now (a later release, a non-goal, a withdrawn row), with the reason in the input's words, or holds `none.` Every other statement belongs to exactly one feature, also one a requirement cannot be written from yet: it becomes that feature's question.
- The last line is that question, as written.

When the input is a file with labels, check the draft before replying, and fix what it prints until it ends `0 to fix`:

```bash
python3 <this skill folder>/scripts/split.py <the document> - <<'EOF'
<the draft proposal>
EOF
```

## What a feature is

- **A slice, not a layer.** A feature is something a user can see working, and its code can merge on its own once the features it needs have merged. Name it for what its user does (`appointments`, `check-in`). A layer or a component (`database`, `api`, `notification-service`) is never a feature: its statements go to the features whose users see them.
- **At most 20 statements each, and no more features than that takes.** Start from the input's own areas. An area of 20 statements or fewer is one feature: do not cut it. Cut an area over 20 between two of its flows, and never cut a flow in two. Do not join areas to fill a feature.
- **Build order.** A feature whose statements rely on what another feature builds (a status it sets, a record it stores) comes after it and names it under `Needs`.
- **A rule for every feature has one home.** Statements that hold for every feature (who may sign in, what each screen or each request must do, a standard the whole product meets) go together in one feature, named `foundation` unless the user names it. It is first in the list, and every other feature needs it. Propose it only when the input has such statements.

## After the answer

- **The user changes the split:** reply with the whole proposal again, changed and checked, and the same question.
- **The user asks for one spec:** write it from the whole input, as the workflow says.
- **The user names a feature,** or says the first: save the list, then write that feature.

Save the list as `features.md` in the folder that holds the feature folders (`<spec_output_dir>/features.md`), in this form, and run `split.py <the document> <that file>` on it. With no folder (chat only), save nothing.

```markdown
# Features

**Source:** `docs/product-requirements.md`

In build order. The requirements of each are in `<feature>/requirements.md` beside this file.

- `foundation`: PR-01 to PR-06, PR-58. Staff sign in, and each clinic sees only its own records.
- `appointments`: PR-07 to PR-24. An owner books, moves, and cancels an appointment. Needs `foundation`.

In no feature: PR-42, PR-61 (release 2).
```

## Writing a feature

A feature that `features.md` lists is written from its own statements, by the workflow and the rules as for any input, to `<feature>/requirements.md` beside `features.md`. A request that names a feature the list holds, or asks for the next one (the first in the list with no `requirements.md`), is written this way with no new proposal.

1. **Read the Source document through the script,** which leaves out the statements of the other features, and do not read the document itself:

   ```bash
   python3 <this skill folder>/scripts/split.py <the document> <features.md> <the feature>
   ```

   When you cannot run commands, or the document has no labels, read the document and pass over the other features' statements.
2. **Read the `requirements.md` of each feature this one needs,** where it exists.
3. **Write requirements and questions only from the statements the list gives this feature.** A statement of another feature gets no requirement and no question here.
4. **Name what the needed features already require,** as [A requirement in another feature's file](#a-requirement-in-another-features-file) says.
5. **Check each requirement for coverage gaps** as the checklist says. The file is one spec of at most 20 statements, and what the other features hold makes none of its own cases settled.

The reply is the one [Output](../SKILL.md#output) gives. The first reply that writes a feature is that feature's first reply, also when it follows a proposal in the same conversation: its lines carry no `(new)` marker, and it is linted without `--follow-up`.

[trace.py](../scripts/trace.py) reads `features.md` and checks the file against this feature's statements only. Change `features.md` only when the user changes the split: a statement moves between two lines, never into both.

## A requirement in another feature's file

- **Its ID is `<feature>/<ID>`:** `foundation/NFR-002`. An ID with no feature before it belongs to the file it is written in. Use the long form wherever a requirement, a question, or a Source comment names a requirement of another feature.
- **Never repeat it.** A feature's file holds no copy of a requirement that another feature's file holds, in the same words or in others.
- **Name it where this feature must meet it.** Go through each requirement in the file of a feature this one needs. When it holds for each of a kind of thing (each page, each request, each change to a record) and this feature's statements add one of that kind (a page, a request, a change), write one requirement here that names it and adds nothing, an `FR` for an `FR` and an `NFR` for an `NFR`:

  ```
  FR-009: The fees page of the web app shall meet foundation/FR-001. <!-- Source: foundation/FR-001 -->

  NFR-001: The fees page of the web app shall meet foundation/NFR-002. <!-- Source: foundation/NFR-002 -->
  ```

  It says which thing of this feature the named requirement holds for, as its subject or after the ID (`The loan service shall meet foundation/FR-002 for the recording of a return.`), and adds no condition and no value. It is a requirement like any other: the plan gives it a phase, and `verify-spec` judges it by the sentence it names. Write these only when that file exists; a needed feature that is not written yet adds nothing here.
