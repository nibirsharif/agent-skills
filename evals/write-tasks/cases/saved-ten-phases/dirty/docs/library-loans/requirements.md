# Requirements Specification: Library Loans

**Version:** 1.0
**Date:** 2026-03-02
**Author:** Not given.
**Status:** Draft

## 1. Summary

Members of a public library register, search the catalogue, borrow, renew, and return copies, and place holds. The loans service reminds them of due dates, records fines, and gives librarians an overdue report.

## 2. Scope

### In Scope

- Member accounts, catalogue search, loans, returns, renewals, holds, reminders, fines, and the overdue report

### Out of Scope

- Buying and cataloguing new copies
- Signing in: a request names its member by ID

**Systems:** loans service

## 3. Functional Requirements

FR-001: When a visitor submits the registration form, the loans service shall create a member account with the submitted name and email address.

FR-002: If a visitor submits the registration form with an email address that a member account already has, then the loans service shall reject the registration.

FR-003: When a member submits a catalogue search, the loans service shall list the copies whose title or author contains the search text.

FR-004: When a librarian scans a member card and a copy at the desk, the loans service shall record a loan of that copy to that member with a due date 21 days after the scan.

FR-005: If a librarian scans a copy for a member who has 10 open loans, then the loans service shall reject the loan.

FR-006: When a librarian scans a returned copy, the loans service shall close the open loan of that copy.

FR-007: If a librarian scans a returned copy that has no open loan, then the loans service shall display the message "Not on loan".

FR-008: When a member renews an open loan, the loans service shall set the loan's due date to 21 days after the renewal.

FR-009: If a member renews a loan that has been renewed 2 times, then the loans service shall reject the renewal.

FR-010: When a member places a hold on a copy that is on loan, the loans service shall add the member to the end of that copy's hold queue.

FR-011: When a librarian scans a returned copy that has a hold queue, the loans service shall email the first member in the queue that the copy is ready to collect.

FR-012: If a member places a hold on a copy whose hold queue already has that member, then the loans service shall reject the hold.

FR-013: When an open loan's due date is 3 days away, the loans service shall email the member a reminder that names the copy and the due date.

FR-014: When an open loan's due date passes, the loans service shall email the member an overdue notice that names the copy.

FR-015: When a librarian scans a returned copy whose loan is past its due date, the loans service shall record a fine of 25 cents for each day past the due date on the member's account.

FR-016: If a librarian scans a copy for a member whose unpaid fines total 10 dollars or more, then the loans service shall reject the loan.

FR-017: When a member opens the loans page, the loans service shall list the member's open loans with the due date of each.

FR-018: When a member requests an export of the loan history, the loans service shall email the member a CSV file of every loan the member has had.

FR-019: When a librarian requests the overdue report, the loans service shall list every open loan past its due date, the longest overdue first.

FR-020: When a librarian requests the overdue report for one branch, the loans service shall list only the open loans past their due date of copies that belong to that branch.

## 4. Non-Functional Requirements

NFR-001: When a member submits a catalogue search, the loans service shall list the matching copies within 2 seconds of the submission.

NFR-002: When an open loan's due date is 3 days away, the loans service shall email the member the reminder before 08:00 local time on that day.

NFR-003: When a librarian requests the overdue report, the loans service shall list the loans within 5 seconds of the request with 10,000 open loans in the database.

## 5. Open Questions

Q-001: What does a member pay for a copy that is reported lost?

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-03-02 | Not given. | Initial draft |

## 7. References

None given.
