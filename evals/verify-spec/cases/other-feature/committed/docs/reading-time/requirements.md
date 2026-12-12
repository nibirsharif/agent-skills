# Requirements: Reading Time

**Version:** 1.0
**Date:** 2026-09-01
**Status:** Draft

## 1. Functional Requirements

FR-001: When a caller passes text to `reading_time`, the textstats library shall return the whole minutes needed to read it at 200 words per minute, rounded up.

FR-002: The `word_count` function of the textstats library shall meet foundation/FR-001.

FR-003: The `reading_time` function of the textstats library shall meet foundation/FR-001.

## 2. Non-Functional Requirements

NFR-001: The `reading_time` function of the textstats library shall meet foundation/NFR-003.

## 3. Open Questions

None.
