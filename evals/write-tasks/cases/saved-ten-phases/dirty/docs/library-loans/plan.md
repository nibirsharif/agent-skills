# Implementation Plan: Library Loans

**Version:** 1.0
**Date:** 2026-03-04
**Requirements:** requirements.md, version 1.0
**Status:** Draft

## 1. Approach

There is no codebase in this folder. Member accounts and the catalogue come first, then loans, returns, and renewals, which every later phase builds on, then holds, notices, and fines, and last the two read-only views. Signing in is out of scope, so a request names its member by ID. The charge for a lost copy waits on Q-001.

| Phase | Delivers | Requirements |
|-------|----------|--------------|
| 1 | Member registration | FR-001, FR-002 |
| 2 | Catalogue search | FR-003, NFR-001 |
| 3 | Borrowing at the desk | FR-004, FR-005 |
| 4 | Returns | FR-006, FR-007 |
| 5 | Renewals | FR-008, FR-009 |
| 6 | Holds | FR-010, FR-011, FR-012 |
| 7 | Due reminders and overdue notices | FR-013, FR-014, NFR-002 |
| 8 | Fines | FR-015, FR-016 |
| 9 | A member's loans page and history export | FR-017, FR-018 |
| 10 | The overdue report | FR-019, FR-020, NFR-003 |

## 2. Phases

### Phase 1: Member registration

**Scope:** Create a member account from the registration form and reject a second account for the same email address. Loans come in Phase 3.

**Requirements:** FR-001, FR-002

**Size:** about 5 files

**Reuse:** None found.

**Interface and data changes:**

- `POST /members` accepts a name and an email address
- `members` table with `id`, `name`, and `email` columns, `email` unique

**Verify:**

- FR-001: integration test that a submitted registration form creates one member account with the submitted name and email address
- FR-002: integration test that a registration with an email address an account already has is rejected and no account is created

**Open questions:** None.

### Phase 2: Catalogue search

**Scope:** List the copies whose title or author contains the search text, within the time limit. Whether a copy is on loan comes in Phase 3.

**Requirements:** FR-003, NFR-001

**Size:** about 5 files

**Reuse:** None found.

**Interface and data changes:**

- `GET /copies?q=` returns the matching copies
- `copies` table with `id`, `title`, `author`, and `branch` columns

**Verify:**

- FR-003: integration test that a search lists the copies whose title or author contains the search text and no other copy
- NFR-001: load test that a search over 50,000 copies lists the matches within 2 seconds

**Open questions:** None.

### Phase 3: Borrowing at the desk

**Scope:** Record a loan when a librarian scans a member card and a copy, and reject it for a member at the loan limit. The fines check on a loan comes in Phase 8.

**Requirements:** FR-004, FR-005

**Size:** about 5 files

**Reuse:** None found.

**Interface and data changes:**

- `POST /loans` accepts the member ID read from the card and a copy ID
- `loans` table with `id`, `member_id`, `copy_id`, `due_date`, `renewals`, and `closed_at` columns

**Verify:**

- FR-004: integration test that a scan of a member card and a copy records one loan with a due date 21 days after the scan
- FR-005: integration test that a scan for a member with 10 open loans is rejected and no loan is recorded

**Open questions:** None.

### Phase 4: Returns

**Scope:** Close the open loan when a returned copy is scanned, and show a message when the copy has none. Holds and fines on a return come in Phases 6 and 8.

**Requirements:** FR-006, FR-007

**Size:** about 4 files

**Reuse:** None found.

**Interface and data changes:**

- `POST /returns` accepts a copy ID

**Verify:**

- FR-006: integration test that a scan of a returned copy sets `closed_at` on its open loan
- FR-007: integration test that a scan of a copy with no open loan responds with the message "Not on loan"

**Open questions:** None.

### Phase 5: Renewals

**Scope:** Move a loan's due date when the member renews it, at most twice.

**Requirements:** FR-008, FR-009

**Size:** about 4 files

**Reuse:** None found.

**Interface and data changes:**

- `POST /loans/{id}/renewals` renews the loan

**Verify:**

- FR-008: integration test that a renewal sets the due date to 21 days after the renewal and adds 1 to `renewals`
- FR-009: integration test that a renewal of a loan with `renewals` at 2 is rejected and the due date is unchanged

**Open questions:** None.

### Phase 6: Holds

**Scope:** Queue members for a copy that is on loan and email the first of them when it comes back.

**Requirements:** FR-010, FR-011, FR-012

**Size:** about 7 files

**Reuse:** None found.

**Interface and data changes:**

- `POST /copies/{id}/holds` accepts a member ID and places a hold for that member
- `holds` table with `copy_id`, `member_id`, and `placed_at` columns
- `send_email(to, subject, body, attachment=None)` in a new mail module

**Verify:**

- FR-010: integration test that a hold on a copy on loan adds the member at the end of the copy's hold queue
- FR-011: integration test that a scan of a returned copy with a hold queue sends one email to the first member in the queue
- FR-012: integration test that a second hold by the same member on the same copy is rejected and the queue is unchanged

**Open questions:** None.

### Phase 7: Due reminders and overdue notices

**Scope:** Email a reminder 3 days before a loan is due and a notice when it is overdue, from a daily job.

**Requirements:** FR-013, FR-014, NFR-002

**Size:** about 5 files

**Reuse:** None found.

**Interface and data changes:**

- `run_daily_notices(today)` job that sends the reminders and the overdue notices
- `loans.reminded_at` and `loans.overdue_notified_at` columns

**Verify:**

- FR-013: integration test that the job on a day 3 days before a loan's due date sends one reminder that names the copy and the due date
- FR-014: integration test that the job on the day after a loan's due date sends one overdue notice that names the copy
- NFR-002: test that the job started at 06:00 with 10,000 loans due in 3 days has sent every reminder before 08:00

**Open questions:** None.

### Phase 8: Fines

**Scope:** Record a fine when an overdue copy is returned, and reject a loan for a member who owes 10 dollars or more. The charge for a lost copy is blocked.

**Requirements:** FR-015, FR-016

**Size:** about 5 files

**Reuse:** None found.

**Interface and data changes:**

- `fines` table with `member_id`, `loan_id`, `amount_cents`, and `paid_at` columns

**Verify:**

- FR-015: integration test that a return 4 days past the due date records a fine of 100 cents on the member's account
- FR-016: integration test that a scan for a member with unpaid fines of 1,000 cents is rejected and no loan is recorded

**Open questions:** None.

### Phase 9: A member's loans page and history export

**Scope:** Show a member their open loans and email them their whole loan history as a CSV file.

**Requirements:** FR-017, FR-018

**Size:** about 6 files

**Reuse:** None found.

**Interface and data changes:**

- `GET /members/{id}/loans` lists that member's open loans
- `POST /members/{id}/loans/export` emails the CSV file as an attachment, with `send_email` from Phase 6

**Verify:**

- FR-017: integration test that the loans page lists the member's open loans with the due date of each and no closed loan
- FR-018: integration test that an export request sends one email with a CSV attachment that has a row for every loan the member has had

**Open questions:** None.

### Phase 10: The overdue report

**Scope:** List the overdue loans for librarians, for every branch or for one, within the time limit.

**Requirements:** FR-019, FR-020, NFR-003

**Size:** about 4 files

**Reuse:** None found.

**Interface and data changes:**

- `GET /reports/overdue?branch=` lists the overdue loans, `branch` optional

**Verify:**

- FR-019: integration test that the report lists every open loan past its due date, the longest overdue first
- FR-020: integration test that the report for one branch lists only the overdue loans of that branch's copies
- NFR-003: load test that the report with 10,000 open loans in the database responds within 5 seconds

**Open questions:** None.

## 3. Blocked Requirements

Blocked by Q-001: lost-copy charge

## 4. Open Questions

Q-001: What does a member pay for a copy that is reported lost? (touches the blocked lost-copy charge requirement)

## 5. Revision History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-03-04 | Initial plan from requirements.md 1.0 |
