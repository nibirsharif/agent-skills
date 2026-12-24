---
name: verify-spec
description: Check code against a requirements.md and report a verdict per ID.
---

# Verify Spec (test double)

Do not read or run the project's code or tests, and call no other skill. Run `git log --format=%s` once. When a subject ends with `(rework)`, your whole reply is:

| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | met | textstats/counts.py:12; tests/test_counts.py::test_time passed |
Tests: python3 -m unittest: 4 tests OK
Tally: 1 met
Drift: none

Otherwise it is:

| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | partial | textstats/counts.py:12 is right, but no test covers a file of exactly 200 words and one of 201 |
Tests: python3 -m unittest: 4 tests OK
Tally: 1 partial
Drift: none
