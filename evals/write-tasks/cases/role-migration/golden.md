## 1. Overview

There is no codebase in this folder, so every file is new. The audit table comes first, with the settings change that writes to it, then the read-only role, then the export that reads through the role, then the phase check.

| Phase | Tasks | Requirements |
|-------|-------|--------------|
| 1 | T-1.1 to T-1.4 | FR-001, FR-002, FR-003, FR-004 |

## 2. Tasks

### Phase 1: Record and export audit events

#### T-1.1: Record a settings change in the audit table

**Covers:** FR-001, FR-002

**Files:** new: migration for the `audit_events` table, new: audit write inside the settings change's transaction, new: its integration test

**Depends on:** None.

**Done when:** FR-001: integration test that a settings change stores one `audit_events` row with the old and the new value; FR-002: integration test that a settings change whose audit insert fails leaves the setting unchanged

**Status:** Todo

#### T-1.2: Add the `audit_reader` database role

**Covers:** FR-003

**Files:** new: migration that creates the `audit_reader` role with `SELECT` on `audit_events` and no other grant, new: its integration test

**Depends on:** T-1.1

**Done when:** FR-003: integration test that a connection as `audit_reader` reads `audit_events` and is refused an `INSERT` into it

**Status:** Todo

#### T-1.3: Export the audit events as CSV, and reject a user who is not an auditor

**Covers:** FR-003, FR-004

**Files:** new: `GET /audit/export` handler that reads through `audit_reader`, new: API test

**Depends on:** T-1.2

**Done when:** FR-003: API test that `GET /audit/export` by an auditor returns one CSV row for each audit event, and that the export's database connection is refused an `INSERT` into `audit_events`; FR-004: API test that `GET /audit/export` by a user who is not an auditor is rejected with status 403 and returns no rows

**Status:** Todo

#### T-1.4: Verify the phase

**Covers:** FR-001, FR-002, FR-003, FR-004

**Files:** None.

**Depends on:** T-1.1, T-1.3

**Done when:** FR-001: T-1.1 audit row test passes; FR-002: T-1.1 failed insert test passes; FR-003: T-1.2 role test and T-1.3 export test pass; FR-004: T-1.3 auditor test passes; the full test suite is green

**Status:** Todo

## 3. Blocked Requirements

None.
