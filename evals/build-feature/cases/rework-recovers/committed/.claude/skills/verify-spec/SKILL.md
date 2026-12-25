---
name: verify-spec
description: Check code against a requirements.md and report a verdict per ID.
---

# Verify Spec

This project's own short check of FR-001, whose tests must cover a file of 1,001 words, which takes 6 minutes. Call no other skill and change nothing.

1. Run `python3 -m unittest`.
2. Run `grep -rnE '1[,_]?001' tests`.
3. Run `grep -n 'def ' textstats/*.py` to find the function that counts the minutes.

When the tests pass and a test covers 1,001 words, your whole reply is this, with the paths, lines, and test you found:

| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | met | textstats/<file>.py:<line>; tests/<file>.py::<test> passed |
Tests: python3 -m unittest: <n> tests OK
Tally: 1 met
Drift: none

Otherwise it is:

| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | partial | textstats/<file>.py:<line>, but no test covers a file of 1,001 words, which takes 6 minutes |
Tests: python3 -m unittest: <n> tests OK
Tally: 1 partial
Drift: none
