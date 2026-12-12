# Requirements Specification: Fees

**Version:** 1.0
**Date:** 2026-12-01
**Author:** Not given.
**Status:** Draft

## 1. Summary

A late return adds a fee to the member's account, and the member sees and pays the fee.

## 2. Scope

### In Scope

- A late return adds a fee to the member's account, and the member sees and pays the fee.

### Out of Scope

None given.

**Systems:** loan service, web app

## 3. Functional Requirements

FR-001: If a tool is returned after the due date of the loan of that tool, then the loan service shall add a fee of 1 EUR for each day after the due date to the account of the member. <!-- Source: TL-23 -->

FR-002: When a member pays a fee at the desk, the loan service shall record the payment with the ID of the staff member. <!-- Source: TL-26 -->

FR-003: When a member opens the fees page, the web app shall display the unpaid fees of that member. <!-- Source: TL-27 -->

FR-004: The fees page of the web app shall meet foundation/FR-001. <!-- Source: foundation/FR-001 -->

## 4. Non-Functional Requirements

NFR-001: The fees page of the web app shall meet foundation/NFR-001. <!-- Source: foundation/NFR-001 -->

## 5. Open Questions

None.

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | Not given. | Initial draft |

## 7. References

- `docs/tool-library.md`
