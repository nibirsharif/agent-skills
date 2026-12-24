| ID | Verdict | Evidence |
|----|---------|----------|
| FR-001 | met | textstats/counts.py:17; tests/test_counts.py::ReadingTime::test_rounds_up_at_default_speed passed |
| FR-002 | untested | textstats/counts.py:15; no test passes a non-string to reading_time |
| FR-003 | skipped | not named |
| FR-005 | met | textstats/counts.py:17; tests/test_counts.py::ReadingTime::test_empty_text_is_zero passed |
Tests: python3 -m unittest: 4 tests OK
Tally: 2 met, 1 untested
Drift: not checked (no feature branch)
