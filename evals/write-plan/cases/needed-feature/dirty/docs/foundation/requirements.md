# Requirements Specification: Foundation

**Version:** 1.0
**Date:** 2026-12-01
**Author:** Not given.
**Status:** Draft

## 1. Summary

The rules that hold for every part of the tool library: signing in, accessibility, and the record of staff changes.

## 2. Scope

### In Scope

- The rules that hold for every part of the tool library: signing in, accessibility, and the record of staff changes.

### Out of Scope

None given.

**Systems:** web app, loan service

## 3. Functional Requirements

FR-001: If a visitor who is not signed in requests a page other than the sign-in page, then the web app shall display the sign-in page. <!-- Source: TL-01 -->

FR-002: When a staff member changes a record, the loan service shall store the ID of that staff member and the time of the change with the record. <!-- Source: TL-03 -->

## 4. Non-Functional Requirements

NFR-001: The web app shall comply with WCAG 2.2 level AA on each page. <!-- Source: TL-02 -->

## 5. Open Questions

None.

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | Not given. | Initial draft |

## 7. References

- `docs/tool-library.md`
