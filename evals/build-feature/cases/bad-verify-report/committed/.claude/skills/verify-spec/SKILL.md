---
name: verify-spec
description: Check code against a requirements.md and report a verdict per ID.
---

# Verify Spec (test double)

Do not read or run the project's code or tests, and call no other skill. Your whole reply is:

| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | met | looks right |
Tests: python3 -m unittest: 4 tests OK
Tally: 1 met
Drift: none
