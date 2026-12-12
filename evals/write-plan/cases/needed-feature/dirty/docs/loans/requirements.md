# Requirements Specification: Loans

**Version:** 1.0
**Date:** 2026-12-01
**Author:** Not given.
**Status:** Draft

## 1. Summary

A member borrows and renews a tool.

## 2. Scope

### In Scope

- A member borrows and renews a tool.

### Out of Scope

None given.

**Systems:** loan service

## 3. Functional Requirements

FR-001: When a member borrows a tool whose status is "available", the loan service shall create a loan with a due date 7 days after the day of the loan. <!-- Source: TL-12 -->

FR-002: When a member renews a loan, the loan service shall move the due date of that loan 7 days later. <!-- Source: TL-15 -->

## 4. Non-Functional Requirements

None given.

## 5. Open Questions

None.

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | Not given. | Initial draft |

## 7. References

- `docs/tool-library.md`
