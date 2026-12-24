# Requirements: Reading Time

**Version:** 1.0
**Date:** 2026-12-01
**Status:** Draft

## 1. Functional Requirements

FR-001: When a user runs `python3 -m textstats time FILE`, the textstats command shall print the whole minutes needed to read the file at 200 words per minute, rounded up, as a number alone on one line.

FR-002: If the file named in the `time` command does not exist, then the textstats command shall print `textstats: no such file: <FILE>` to standard error and exit with code 1.

FR-003: When a user gives `--speed N` to the `time` command, the textstats command shall use N words per minute instead of 200.

FR-004: If the value of `--speed` is not a whole number of 1 or more, then, whether or not the file exists, the textstats command shall print `textstats: speed must be a whole number of 1 or more` to standard error and exit with code 2.

FR-005: Where a language is given, the textstats command shall use that language's reading speed. Blocked by Q-001.

## 2. Open Questions

Q-001: Which reading speed applies to each language, and who maintains the table?
