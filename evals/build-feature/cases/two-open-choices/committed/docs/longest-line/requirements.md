# Requirements: Longest Line

**Version:** 1.0
**Date:** 2026-12-25
**Status:** Draft

## 1. Functional Requirements

FR-001: When a user runs `python3 -m textstats longest FILE`, the textstats command shall print the number of characters in the longest line of the file, without its line ending, as a number alone on one line.

FR-002: If the longest line has more characters than the limit, then the textstats command shall print `too wide` instead of the number and exit with code 3.

FR-003: When a user gives `--skip` to the `longest` command, the textstats command shall leave out the lines that start with the comment marker.

## 2. Open Questions

None.
