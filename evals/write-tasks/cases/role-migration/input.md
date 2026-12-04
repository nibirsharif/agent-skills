Break the audit-export plan into tasks. There is no codebase in this folder, and the plan is not on disk; this is docs/specs/audit-export/plan.md:

```markdown
# Implementation Plan: Audit Export

**Version:** 1.0
**Date:** 2026-03-17
**Requirements:** requirements.md, version 1.0
**Status:** Draft

## 1. Approach

There is no codebase in this folder. One phase delivers everything that is written.

| Phase | Delivers | Requirements |
|-------|----------|--------------|
| 1 | Record and export audit events | FR-001, FR-002, FR-003, FR-004 |

## 2. Phases

### Phase 1: Record and export audit events

**Scope:** Record each settings change as an audit event, and let an auditor export the events through a database role that can only read them.

**Requirements:** FR-001, FR-002, FR-003, FR-004

**Size:** about 6 files

**Reuse:** None found.

**Interface and data changes:**

- `audit_events` table: `id`, `user_id`, `setting`, `old_value`, `new_value`, `changed_at`
- `audit_reader` database role with `SELECT` on `audit_events` and no other grant
- `GET /audit/export` returns the audit events as CSV, read through `audit_reader`

**Verify:**

- FR-001: integration test that a settings change stores one `audit_events` row with the old and the new value
- FR-002: integration test that a settings change whose audit insert fails leaves the setting unchanged
- FR-003: API test that `GET /audit/export` by an auditor returns one CSV row for each audit event, and that the export's database connection is refused an `INSERT` into `audit_events`
- FR-004: API test that `GET /audit/export` by a user who is not an auditor is rejected with status 403 and returns no rows

**Open questions:** None.

## 3. Blocked Requirements

None.

## 4. Open Questions

None.

## 5. Revision History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-03-17 | Initial plan from requirements.md 1.0 |
```
