# Requirements Specification: Library Lending

**Version:** 1.2
**Date:** 2026-05-14
**Author:** Not given.
**Status:** Draft

## 1. Summary

Members of a city library find titles, place holds, borrow and return copies at a desk or a self-checkout kiosk, and pay fees. Staff run the catalogue, the branches, transfers between branches, and the reports.

## 2. Scope

### In Scope

- Catalogue search, holds, checkout at a desk and at a self-checkout kiosk, renewals, and returns
- Overdue fines, lost copies, fee payments, and loan notices
- Registration, library cards, sign-in, the membership term, loan history, and the export of personal data
- Study rooms and e-books
- Titles, copies, stocktakes, transfers between branches, branches, staff accounts, desk checkout without a connection, and reports

### Out of Scope

- Buying titles from suppliers
- Events at the branches

**Systems:** catalogue service, membership service, lending service, holds service, fees service, payment service, notification service, transfer service, branch directory service, access service, room booking service, digital lending service, reporting service, member web app, staff console, self-checkout kiosk

## 3. Functional Requirements

FR-001: When a member submits a search text, the catalogue service shall return the titles whose name contains the search text. <!-- Source: product document, section 1, row 1 -->

FR-002: When a member submits a search text, the catalogue service shall return the titles whose author contains the search text. <!-- Source: product document, section 1, row 2 -->

FR-003: When a member submits a search text, the catalogue service shall return the titles that have a subject that contains the search text. <!-- Source: product document, section 1, row 3 -->

FR-004: If a member submits a search text of fewer than 2 characters, then the catalogue service shall reject the search. <!-- Source: product document, section 1, row 4 -->

FR-005: If a search matches no title, then the member web app shall display the message "No titles match your search". <!-- Source: product document, section 1, row 5 -->

FR-006: When a search matches more than 20 titles, the catalogue service shall return the titles in pages of 20 titles. <!-- Source: product document, section 1, row 6 -->

FR-007: When a member filters search results by a format, the member web app shall display the titles of that format and no other title. <!-- Source: product document, section 1, row 7 -->

FR-008: When a member filters search results by a branch, the member web app shall display the titles that have at least one copy whose home branch is that branch. <!-- Source: product document, section 1, row 8 -->

FR-009: When a member sorts search results by publication year, the member web app shall display the titles from the latest publication year to the earliest publication year. <!-- Source: product document, section 1, row 9 -->

FR-010: When a member opens the page of a title, the member web app shall display the number of available copies of the title at each branch. <!-- Source: product document, section 1, row 10 -->

FR-011: While a title is marked as withdrawn, the catalogue service shall not return the title in search results. <!-- Source: product document, section 1, row 11 -->

FR-012: When a member places a hold on a title with a pickup branch, the holds service shall create a hold with the status "waiting". <!-- Source: product document, section 2, row 1 -->

FR-013: If a member who has 10 open holds places a hold, then the holds service shall reject the hold. <!-- Source: product document, section 2, row 2 -->

FR-014: If a member places a hold on a title that the member has on loan, then the holds service shall reject the hold. <!-- Source: product document, section 2, row 3 -->

FR-015: If a member places a hold on a title on which the member has an open hold, then the holds service shall reject the hold. <!-- Source: product document, section 2, row 4 -->

FR-016: If a member whose member account does not have the status "active" places a hold, then the holds service shall reject the hold. <!-- Source: product document, section 2, row 5 -->

FR-017: While a branch is marked as closed, the member web app shall not offer the branch as a pickup branch. <!-- Source: product document, section 2, row 6 -->

FR-018: When a member opens the holds page, the member web app shall display the title, the status, and the queue position of each open hold of the member. <!-- Source: product document, section 2, row 7 -->

FR-019: When a member cancels a waiting hold, the holds service shall set the status of the hold to "cancelled". <!-- Source: product document, section 2, row 8 -->

FR-020: When a member changes the pickup branch of a waiting hold, the holds service shall store the new pickup branch of the hold. <!-- Source: product document, section 2, row 9 -->

FR-021: When a member suspends a waiting hold until a date, the holds service shall mark the hold as suspended until that date. <!-- Source: product document, section 2, row 10 -->

FR-022: While a hold is marked as suspended, the holds service shall not assign a copy to the hold. <!-- Source: product document, section 2, row 11 -->

FR-023: When the lending service closes a loan of a copy whose title has a waiting hold, the holds service shall assign the copy to the waiting hold with the earliest creation time. <!-- Source: product document, section 3, row 1 -->

FR-024: When the holds service assigns a copy that is at the pickup branch of the hold, the holds service shall set the status of the hold to "ready". <!-- Source: product document, section 3, row 2 -->

FR-025: When the holds service assigns a copy that is at a branch other than the pickup branch of the hold, the transfer service shall create a transfer of the copy to the pickup branch. <!-- Source: product document, section 3, row 3 -->

FR-026: When a transfer of an assigned copy arrives at the pickup branch of the hold, the holds service shall set the status of the hold to "ready". <!-- Source: product document, section 3, row 4 -->

FR-027: When the holds service sets the status of a hold to "ready", the notification service shall send a pickup notice with the title, the pickup branch, and the last pickup day to the member. <!-- Source: product document, section 3, row 5 -->

FR-028: Withdrawn. Moved to NFR-004.

FR-029: If a member has not collected a ready hold 7 days after the holds service set the status of the hold to "ready", then the holds service shall set the status of the hold to "expired". <!-- Source: product document, section 3, row 7 -->

FR-030: When the holds service sets the status of a hold to "expired", the holds service shall release the copy of the hold. <!-- Source: product document, section 3, row 8 -->

FR-031: When a member cancels a ready hold, the holds service shall release the copy of the hold. <!-- Source: product document, section 3, row 9 -->

FR-032: When the holds service releases a copy whose title has a waiting hold, the holds service shall assign the copy to the waiting hold with the earliest creation time. <!-- Source: product document, section 3, row 10 -->

FR-033: When the lending service creates a loan of an assigned copy to the member of the hold, the holds service shall set the status of the hold to "collected". <!-- Source: product document, section 3, row 11 -->

FR-034: If a staff member checks out an assigned copy to a member other than the member of the hold, then the lending service shall reject the checkout. <!-- Source: product document, section 3, row 12 -->

FR-035: When a staff member opens the hold shelf list of a branch, the staff console shall display the ready holds of the branch in the order of the last pickup day. <!-- Source: product document, section 3, row 13 -->

FR-036: When a staff member scans a library card and an available copy at a desk, the lending service shall create a loan of the copy to the member of the library card. <!-- Source: product document, section 4, row 1 -->

FR-037: When the lending service creates a loan, the lending service shall set the due date of the loan to the checkout date plus the loan period of the format of the title. <!-- Source: product document, section 4, row 2 -->

FR-038: When an administrator sets the loan period of a format in days, the lending service shall store the loan period of the format. <!-- Source: product document, section 4, row 3 -->

FR-039: When the lending service creates a loan, the catalogue service shall set the status of the copy to "on loan". <!-- Source: product document, section 4, row 4 -->

FR-040: When the lending service creates a loan, the lending service shall record the branch of the checkout with the loan. <!-- Source: product document, section 4, row 5 -->

FR-041: If a staff member checks out a copy that is marked as reference-only, then the lending service shall reject the checkout. <!-- Source: product document, section 4, row 6 -->

FR-042: If a member who has 12 loans checks out a copy, then the lending service shall reject the checkout. <!-- Source: product document, section 4, row 7 -->

FR-043: If a member whose unpaid fees are more than 10 EUR checks out a copy, then the lending service shall reject the checkout. <!-- Source: product document, section 4, row 8 -->

FR-044: If a member whose member account does not have the status "active" checks out a copy, then the lending service shall reject the checkout. <!-- Source: product document, section 4, row 9 -->

FR-045: If a member whose postal address is not confirmed and who has 2 loans checks out a copy, then the lending service shall reject the checkout. <!-- Source: product document, section 4, row 10 -->

FR-046: When the lending service rejects a checkout at a desk, the staff console shall display the reason for the rejection. <!-- Source: product document, section 4, row 11 -->

FR-047: When the lending service creates a loan, the notification service shall send a loan receipt with the title and the due date to the member. <!-- Source: product document, section 4, row 12 -->

FR-048: When a member scans a library card at a self-checkout kiosk, the self-checkout kiosk shall prompt the member for the PIN of the member. <!-- Source: product document, section 5, row 1 -->

FR-049: When a member enters the correct PIN at a self-checkout kiosk, the self-checkout kiosk shall start a kiosk session for the member. <!-- Source: product document, section 5, row 2 -->

FR-050: If a member enters a wrong PIN 3 times at a self-checkout kiosk without a correct PIN, then the self-checkout kiosk shall end the PIN prompt and display the message "Too many attempts. Ask at the desk". <!-- Source: product document, section 5, row 3 -->

FR-051: When a member scans a copy during a kiosk session, the self-checkout kiosk shall send a checkout request for the copy to the lending service. <!-- Source: product document, section 5, row 4 -->

FR-052: When the lending service rejects a checkout request of a self-checkout kiosk, the self-checkout kiosk shall display the reason for the rejection. <!-- Source: product document, section 5, row 5 -->

FR-053: If the self-checkout kiosk receives no reply from the lending service within 10 seconds of a checkout request, then the self-checkout kiosk shall display the message "Checkout is unavailable. Ask at the desk". <!-- Source: product document, section 5, row 6 -->

FR-054: When a member ends a kiosk session, the self-checkout kiosk shall print a receipt with the title and the due date of each loan of the kiosk session. <!-- Source: product document, section 5, row 7 -->

FR-055: When a kiosk session has received no input for 60 seconds, the self-checkout kiosk shall end the kiosk session. <!-- Source: product document, section 5, row 8 -->

FR-056: While a self-checkout kiosk is in maintenance mode, the self-checkout kiosk shall display the message "Out of service". <!-- Source: product document, section 5, row 9 -->

FR-057: If a member scans a blocked library card at a self-checkout kiosk, then the self-checkout kiosk shall display the message "This card is blocked. Ask at the desk". <!-- Source: product document, section 5, row 10 -->

FR-058: When a member renews a loan, the lending service shall set the due date of the loan to the renewal date plus the loan period of the format of the title. <!-- Source: product document, section 6, row 1 -->

FR-059: If a member renews a loan that has 2 renewals, then the lending service shall reject the renewal. <!-- Source: product document, section 6, row 2 -->

FR-060: If a member renews a loan of a copy whose title has a waiting hold, then the lending service shall reject the renewal. <!-- Source: product document, section 6, row 3 -->

FR-061: If a member renews a loan that is more than 7 days overdue, then the lending service shall reject the renewal. <!-- Source: product document, section 6, row 4 -->

FR-062: When the lending service rejects a renewal, the member web app shall display the reason for the rejection. <!-- Source: product document, section 6, row 5 -->

FR-063: When a member opens the loans page, the member web app shall display the title, the due date, and the number of renewals of each loan of the member. <!-- Source: product document, section 6, row 6 -->

FR-064: Where the automatic renewal module is installed, when the due date of a loan begins in the time zone of the branch of the checkout, the lending service shall renew the loan. <!-- Source: product document, section 6, row 7 -->

FR-065: Where the automatic renewal module is installed, if the lending service rejects an automatic renewal, then the notification service shall send the reason for the rejection to the member. <!-- Source: product document, section 6, row 8 -->

FR-066: When a staff member scans a copy that is on loan at a returns desk, the lending service shall close the loan of the copy with the time of the scan as the return time. <!-- Source: product document, section 7, row 1 -->

FR-067: When the lending service closes a loan of a copy whose title has no waiting hold at the home branch of the copy, the catalogue service shall set the status of the copy to "available". <!-- Source: product document, section 7, row 2 -->

FR-068: When the lending service closes a loan of a copy whose title has no waiting hold at a branch that is not the home branch of the copy, the transfer service shall create a transfer of the copy to the home branch. <!-- Source: product document, section 7, row 3 -->

FR-069: If a staff member scans a copy that is not on loan at a returns desk, then the staff console shall display the message "This copy is not on loan". <!-- Source: product document, section 7, row 4 -->

FR-070: When a staff member records a return from the book drop of a branch, the lending service shall close the loan with the last closing time of the branch as the return time. <!-- Source: product document, section 7, row 5 -->

FR-071: When a staff member marks a copy as damaged at the return of the copy, the fees service shall add a damage fee of 5 EUR to the unpaid fees of the member of the loan. <!-- Source: product document, section 7, row 6 -->

FR-072: When the lending service closes a loan at a returns desk, the staff console shall display the unpaid fees of the member of the loan. <!-- Source: product document, section 7, row 7 -->

FR-073: While a loan is overdue, when a day ends in the time zone of the branch of the checkout, the fees service shall add 0.20 EUR to the overdue fine of the loan. <!-- Source: product document, section 8, row 1 -->

FR-074: While the overdue fine of a loan is 8 EUR, the fees service shall not add an amount to the overdue fine of the loan. <!-- Source: product document, section 8, row 2 -->

FR-075: While the branch of the checkout of a loan is on a closure day, the fees service shall not add an amount to the overdue fine of the loan. <!-- Source: product document, section 8, row 3 -->

FR-076: While the member of a loan is under 14 years of age, the fees service shall not add an amount to the overdue fine of the loan. <!-- Source: product document, section 8, row 4 -->

FR-077: When the lending service closes an overdue loan, the fees service shall add the overdue fine of the loan to the unpaid fees of the member. <!-- Source: product document, section 8, row 5 -->

FR-078: Withdrawn.

FR-079: When a loan becomes 28 days overdue, the catalogue service shall set the status of the copy of the loan to "lost". <!-- Source: product document, section 8, row 7 -->

FR-080: When the catalogue service sets the status of a copy on loan to "lost", the fees service shall add the replacement price of the copy to the unpaid fees of the member of the loan. <!-- Source: product document, section 8, row 8 -->

FR-081: When a member returns a copy whose status is "lost", the fees service shall remove the replacement price of the copy from the unpaid fees of the member. <!-- Source: product document, section 8, row 9 -->

FR-082: When a staff member waives a fee with a reason, the fees service shall remove the fee from the unpaid fees of the member and record the staff member and the reason. <!-- Source: product document, section 8, row 10 -->

FR-083: If a staff member whose role is not "branch manager" waives a fee of more than 20 EUR, then the fees service shall reject the waiver. <!-- Source: product document, section 8, row 11 -->

FR-084: When a member opens the fees page, the member web app shall display the amount, the reason, and the date of each unpaid fee of the member. <!-- Source: product document, section 9, row 1 -->

FR-085: When a member pays unpaid fees by card in the member web app, the payment service shall request the amount from the card provider. <!-- Source: product document, section 9, row 2 -->

FR-086: When the card provider confirms a payment, the fees service shall deduct the amount of the payment from the unpaid fees of the member. <!-- Source: product document, section 9, row 3 -->

FR-087: If the card provider declines a payment, then the member web app shall display the message "Payment declined. No fee was paid". <!-- Source: product document, section 9, row 4 -->

FR-088: If the payment service receives no reply from the card provider within 30 seconds of a request, then the payment service shall mark the payment as failed. <!-- Source: product document, section 9, row 5 -->

FR-089: If a member pays an amount greater than the unpaid fees of the member, then the fees service shall reject the payment. <!-- Source: product document, section 9, row 6 -->

FR-090: When a staff member records a cash payment at a desk, the fees service shall deduct the amount of the payment from the unpaid fees of the member. <!-- Source: product document, section 9, row 7 -->

FR-091: When the fees service deducts a payment, the notification service shall send a payment receipt with the amount and the date to the member. <!-- Source: product document, section 9, row 8 -->

FR-092: When a branch manager refunds a card payment, the payment service shall return the amount of the payment to the card of the payment. <!-- Source: product document, section 9, row 9 -->

FR-093: The payment service shall not store full card numbers. <!-- Source: product document, section 9, row 10 -->

FR-094: When a loan is 3 days before the due date, the notification service shall send a due-date reminder with the title and the due date to the member. <!-- Source: product document, section 10, row 1 -->

FR-095: When a loan becomes 1 day overdue, the notification service shall send a first overdue notice with the title to the member. <!-- Source: product document, section 10, row 2 -->

FR-096: When a loan becomes 14 days overdue, the notification service shall send a second overdue notice with the title and the replacement price of the copy to the member. <!-- Source: product document, section 10, row 3 -->

FR-097: While the notice channel of a member is "text message", the notification service shall send each notice to the mobile number of the member. <!-- Source: product document, section 10, row 4 -->

FR-098: While the notice channel of a member is "email", the notification service shall send each notice to the email address of the member. <!-- Source: product document, section 10, row 5 -->

FR-099: When a member sets the notice channel, the membership service shall store the notice channel of the member. <!-- Source: product document, section 10, row 6 -->

FR-100: If an email notice to a member bounces, then the notification service shall mark the email address of the member as undeliverable. <!-- Source: product document, section 10, row 7 -->

FR-101: While the email address of a member is marked as undeliverable, the staff console shall display the warning "Email undeliverable" on the record of the member. <!-- Source: product document, section 10, row 8 -->

FR-102: While a member has opted out of due-date reminders, the notification service shall not send a due-date reminder to the member. <!-- Source: product document, section 10, row 9 -->

FR-103: When a member signs in with a member number and the correct PIN, the membership service shall create a member session. <!-- Source: product document, section 11, row 1 -->

FR-104: If a member enters a wrong PIN 5 times in 15 minutes, then the membership service shall lock the sign-in of the member for 30 minutes. <!-- Source: product document, section 11, row 2 -->

FR-105: When a member changes the PIN with the current PIN and a new PIN of 6 digits, the membership service shall store the new PIN. <!-- Source: product document, section 11, row 3 -->

FR-106: If a member submits a new PIN that does not have 6 digits, then the membership service shall reject the new PIN. <!-- Source: product document, section 11, row 4 -->

FR-107: When a member requests a PIN reset, the notification service shall send a reset link to the email address of the member. <!-- Source: product document, section 11, row 5 -->

FR-108: If a member opens a reset link more than 30 minutes after the notification service sent the reset link, then the membership service shall reject the reset. <!-- Source: product document, section 11, row 6 -->

FR-109: When a member changes the email address, the membership service shall mark the new email address as unverified. <!-- Source: product document, section 11, row 7 -->

FR-110: When a member changes the postal address, the membership service shall mark the postal address as not confirmed. <!-- Source: product document, section 11, row 8 -->

FR-111: When a member with no loan and no unpaid fees closes the member account, the membership service shall set the status of the member account to "closed". <!-- Source: product document, section 11, row 9 -->

FR-112: If a member with at least one loan closes the member account, then the membership service shall reject the closure. <!-- Source: product document, section 11, row 10 -->

FR-113: When a member session has received no request for 20 minutes, the membership service shall end the member session. <!-- Source: product document, section 11, row 11 -->

FR-114: When a resident submits a registration with a name, a date of birth, an email address, and a postal address, the membership service shall create a member account with the status "pending". <!-- Source: product document, section 12, row 1 -->

FR-115: If a resident submits a registration with an email address that another member account has, then the membership service shall reject the registration. <!-- Source: product document, section 12, row 2 -->

FR-116: When the membership service creates a member account with the status "pending", the notification service shall send a verification link to the email address of the member account. <!-- Source: product document, section 12, row 3 -->

FR-117: When a resident opens the verification link of a pending member account, the membership service shall set the status of the member account to "active". <!-- Source: product document, section 12, row 4 -->

FR-118: If a resident opens a verification link more than 48 hours after the notification service sent the verification link, then the membership service shall reject the verification. <!-- Source: product document, section 12, row 5 -->

FR-119: When a staff member confirms the postal address of a member at a desk, the membership service shall mark the postal address as confirmed. <!-- Source: product document, section 12, row 6 -->

FR-120: If a resident under 14 years of age submits a registration without the member number of a guardian, then the membership service shall reject the registration. <!-- Source: product document, section 12, row 7 -->

FR-121: When a resident under 14 years of age submits a registration with the member number of a guardian, the membership service shall link the member account to the member account of the guardian. <!-- Source: product document, section 12, row 8 -->

FR-122: When a staff member issues a library card to a member, the membership service shall store the card number with the member account. <!-- Source: product document, section 13, row 1 -->

FR-123: When a member reports a library card as lost, the membership service shall block the library card. <!-- Source: product document, section 13, row 2 -->

FR-124: When a staff member issues a replacement card to a member, the membership service shall block the earlier library card of the member. <!-- Source: product document, section 13, row 3 -->

FR-125: When a staff member issues a replacement card to a member, the fees service shall add a card fee of 3 EUR to the unpaid fees of the member. <!-- Source: product document, section 13, row 4 -->

FR-126: When a library card has had no scan for 36 months, the membership service shall mark the library card as expired. <!-- Source: product document, section 13, row 5 -->

FR-127: When a member account has had the status "active" for 24 months since the last renewal of the membership, the membership service shall set the status of the member account to "expired". <!-- Source: product document, section 14, row 1 -->

FR-128: When a member account is 30 days before the end of the membership, the notification service shall send a renewal notice to the member. <!-- Source: product document, section 14, row 2 -->

FR-129: When a member with a confirmed postal address renews the membership, the membership service shall set the end of the membership to 24 months after the renewal. <!-- Source: product document, section 14, row 3 -->

FR-130: While a member account has the status "expired", the member web app shall display the message "Your membership has expired. Renew to borrow". <!-- Source: product document, section 14, row 4 -->

FR-131: When a staff member suspends a member account with a reason, the membership service shall set the status of the member account to "suspended" and store the reason. <!-- Source: product document, section 14, row 5 -->

FR-132: When a staff member lifts the suspension of a member account, the membership service shall set the status of the member account to "active". <!-- Source: product document, section 14, row 6 -->

FR-133: When a member account has had the status "closed" for 12 months, the membership service shall delete the personal data of the member account. <!-- Source: product document, section 14, row 7 -->

FR-134: While a member has loan history turned on, when the lending service closes a loan of the member, the lending service shall add the loan to the loan history of the member. <!-- Source: product document, section 15, row 1 -->

FR-135: While a member has loan history turned off, when the lending service closes a loan of the member, the lending service shall delete the link from the loan to the member. <!-- Source: product document, section 15, row 2 -->

FR-136: When a member opens the history page, the member web app shall display the title and the return date of each loan in the loan history of the member. <!-- Source: product document, section 15, row 3 -->

FR-137: When a member deletes an entry of the loan history, the lending service shall delete the entry. <!-- Source: product document, section 15, row 4 -->

FR-138: When a member turns loan history off, the lending service shall delete the loan history of the member. <!-- Source: product document, section 15, row 5 -->

FR-139: When a member exports the loan history, the member web app shall download a CSV file with the title, the checkout date, and the return date of each entry. <!-- Source: product document, section 15, row 6 -->

FR-140: When a member requests a copy of the personal data of the member, the membership service shall create an export file with the profile, the loans, the holds, and the fees of the member. <!-- Source: product document, section 16, row 1 -->

FR-141: When the membership service creates an export file, the notification service shall send a download link to the email address of the member. <!-- Source: product document, section 16, row 2 -->

FR-142: If a member opens a download link more than 7 days after the notification service sent the download link, then the membership service shall reject the download. <!-- Source: product document, section 16, row 3 -->

FR-143: When an administrator adds a study room with a name, a branch, and a seat count, the room booking service shall store the study room. <!-- Source: product document, section 17, row 1 -->

FR-144: When a member opens the rooms page of a branch for a day, the member web app shall display the free 1-hour slots of each study room of the branch on that day. <!-- Source: product document, section 17, row 2 -->

FR-145: When a member books a free slot of a study room, the room booking service shall create a booking of the slot for the member. <!-- Source: product document, section 17, row 3 -->

FR-146: If a member books a slot that has a booking, then the room booking service shall reject the booking. <!-- Source: product document, section 17, row 4 -->

FR-147: If a member who has 2 bookings on a day books a slot on that day, then the room booking service shall reject the booking. <!-- Source: product document, section 17, row 5 -->

FR-148: If a member books a slot outside the opening hours of the branch, then the room booking service shall reject the booking. <!-- Source: product document, section 17, row 6 -->

FR-149: When a member cancels a booking, the room booking service shall release the slot of the booking. <!-- Source: product document, section 17, row 7 -->

FR-150: When the room booking service creates a booking, the notification service shall send a booking confirmation with the study room and the slot to the member. <!-- Source: product document, section 17, row 8 -->

FR-151: If a member has not checked in 15 minutes after the start of the slot of a booking, then the room booking service shall release the slot of the booking. <!-- Source: product document, section 17, row 9 -->

FR-152: When a staff member checks a member in to a booking, the room booking service shall record the check-in time of the booking. <!-- Source: product document, section 17, row 10 -->

FR-153: When an administrator adds a closure day to a branch, the room booking service shall cancel the bookings of the study rooms of the branch on the closure day. <!-- Source: product document, section 17, row 11 -->

FR-154: When the room booking service cancels a booking for a closure day, the notification service shall send a cancellation notice to the member of the booking. <!-- Source: product document, section 17, row 12 -->

FR-155: Where the e-book module is installed, when a librarian adds an e-book title with a licence count, the catalogue service shall store the licence count of the e-book title. <!-- Source: product document, section 18, row 1 -->

FR-156: Where the e-book module is installed, when a member borrows an e-book title that has a free licence, the digital lending service shall create a digital loan of 14 days. <!-- Source: product document, section 18, row 2 -->

FR-157: Where the e-book module is installed, if a member borrows an e-book title that has no free licence, then the digital lending service shall reject the digital loan. <!-- Source: product document, section 18, row 3 -->

FR-158: Where the e-book module is installed, if a member who has 5 digital loans borrows an e-book title, then the digital lending service shall reject the digital loan. <!-- Source: product document, section 18, row 4 -->

FR-159: Where the e-book module is installed, when a digital loan is 14 days old, the digital lending service shall end the digital loan. <!-- Source: product document, section 18, row 5 -->

FR-160: Where the e-book module is installed, when a member returns a digital loan, the digital lending service shall end the digital loan. <!-- Source: product document, section 18, row 6 -->

FR-161: Where the e-book module is installed, when the digital lending service ends a digital loan, the digital lending service shall release the licence of the digital loan. <!-- Source: product document, section 18, row 7 -->

FR-162: Where the e-book module is installed, when a member opens a digital loan, the member web app shall display the e-book in the reader. <!-- Source: product document, section 18, row 8 -->

FR-163: Where the e-book module is installed, if a member opens a digital loan that has ended, then the member web app shall display the message "This loan has ended". <!-- Source: product document, section 18, row 9 -->

FR-164: When a librarian adds a title with an ISBN, a name, an author, a format, and a publication year, the catalogue service shall store the title. <!-- Source: product document, section 19, row 1 -->

FR-165: If a librarian adds a title with an ISBN that another title has, then the catalogue service shall reject the title. <!-- Source: product document, section 19, row 2 -->

FR-166: When a librarian changes the name of a title, the catalogue service shall store the new name of the title. <!-- Source: product document, section 19, row 3 -->

FR-167: When a librarian adds a subject to a title, the catalogue service shall store the subject with the title. <!-- Source: product document, section 19, row 4 -->

FR-168: When a librarian withdraws a title that has no copy, the catalogue service shall mark the title as withdrawn. <!-- Source: product document, section 19, row 5 -->

FR-169: If a librarian withdraws a title that has at least one copy, then the catalogue service shall reject the withdrawal. <!-- Source: product document, section 19, row 6 -->

FR-170: When a librarian adds a copy of a title with a barcode and a home branch, the catalogue service shall store the copy with the status "available". <!-- Source: product document, section 20, row 1 -->

FR-171: If a librarian adds a copy with a barcode that another copy has, then the catalogue service shall reject the copy. <!-- Source: product document, section 20, row 2 -->

FR-172: When a librarian sets the replacement price of a copy in EUR, the catalogue service shall store the replacement price of the copy. <!-- Source: product document, section 20, row 3 -->

FR-173: When a librarian marks a copy as damaged, the catalogue service shall set the status of the copy to "damaged". <!-- Source: product document, section 20, row 4 -->

FR-174: When a librarian marks a damaged copy as repaired, the catalogue service shall set the status of the copy to "available". <!-- Source: product document, section 20, row 5 -->

FR-175: When a librarian changes the home branch of a copy, the catalogue service shall store the new home branch of the copy. <!-- Source: product document, section 20, row 6 -->

FR-176: When a librarian marks a copy as reference-only, the catalogue service shall store the reference-only mark of the copy. <!-- Source: product document, section 20, row 7 -->

FR-177: When a librarian removes a copy that is not on loan, the catalogue service shall mark the copy as removed. <!-- Source: product document, section 20, row 8 -->

FR-178: If a librarian removes a copy that is on loan, then the catalogue service shall reject the removal. <!-- Source: product document, section 20, row 9 -->

FR-179: When a librarian starts a stocktake of a branch, the catalogue service shall create a stocktake that lists the copies with the status "available" at the branch. <!-- Source: product document, section 21, row 1 -->

FR-180: If a librarian starts a stocktake of a branch that has an open stocktake, then the catalogue service shall reject the stocktake. <!-- Source: product document, section 21, row 2 -->

FR-181: When a librarian scans a listed copy during a stocktake, the catalogue service shall mark the copy as seen in the stocktake. <!-- Source: product document, section 21, row 3 -->

FR-182: If a librarian scans a copy that the stocktake does not list, then the staff console shall display the status and the home branch of the copy. <!-- Source: product document, section 21, row 4 -->

FR-183: When a librarian closes a stocktake, the catalogue service shall set the status of each listed copy that is not marked as seen to "missing". <!-- Source: product document, section 21, row 5 -->

FR-184: When a staff member scans a copy with the status "missing" at a desk, the catalogue service shall set the status of the copy to "available". <!-- Source: product document, section 21, row 6 -->

FR-185: When a copy has had the status "missing" for 180 days, the catalogue service shall set the status of the copy to "lost". <!-- Source: product document, section 21, row 7 -->

FR-186: When the transfer service creates a transfer of a copy, the catalogue service shall set the status of the copy to "in transit". <!-- Source: product document, section 22, row 1 -->

FR-187: When a staff member packs a copy for a transfer, the transfer service shall record the dispatch time of the transfer. <!-- Source: product document, section 22, row 2 -->

FR-188: When a staff member scans a copy in transit at the destination branch of the transfer, the transfer service shall mark the transfer as arrived. <!-- Source: product document, section 22, row 3 -->

FR-189: When the transfer service marks a transfer of a copy that is not assigned to a hold as arrived, the catalogue service shall set the status of the copy to "available". <!-- Source: product document, section 22, row 4 -->

FR-190: If a staff member scans a copy in transit at a branch that is not the destination branch of the transfer, then the staff console shall display the destination branch of the transfer. <!-- Source: product document, section 22, row 5 -->

FR-191: If a transfer has not arrived 5 days after the dispatch time, then the transfer service shall mark the transfer as overdue. <!-- Source: product document, section 22, row 6 -->

FR-192: When the transfer service marks a transfer as overdue, the notification service shall send an overdue transfer notice to the branch manager of the destination branch. <!-- Source: product document, section 22, row 7 -->

FR-193: When a staff member opens the transfer list of a branch, the staff console shall display the transfers to the branch and the transfers from the branch that have not arrived. <!-- Source: product document, section 22, row 8 -->

FR-194: When a staff member cancels a transfer that has no dispatch time, the transfer service shall mark the transfer as cancelled. <!-- Source: product document, section 22, row 9 -->

FR-195: When an administrator creates a branch with a name, an address, and a time zone, the branch directory service shall store the branch. <!-- Source: product document, section 23, row 1 -->

FR-196: If an administrator creates a branch with a name that another branch has, then the branch directory service shall reject the branch. <!-- Source: product document, section 23, row 2 -->

FR-197: When an administrator sets the opening hours of a branch for a weekday, the branch directory service shall store the opening hours of the branch for that weekday. <!-- Source: product document, section 23, row 3 -->

FR-198: When an administrator adds a closure day to a branch, the branch directory service shall store the closure day of the branch. <!-- Source: product document, section 23, row 4 -->

FR-199: When a member opens the page of a branch, the member web app shall display the address, the opening hours, and the closure days of the branch. <!-- Source: product document, section 23, row 5 -->

FR-200: When an administrator closes a branch that is the home branch of no copy, the branch directory service shall mark the branch as closed. <!-- Source: product document, section 23, row 6 -->

FR-201: When an administrator creates a staff account with a name, an email address, a role, and a branch, the access service shall store the staff account. <!-- Source: product document, section 24, row 1 -->

FR-202: When a staff member signs in with an email address and the correct password, the access service shall create a staff session. <!-- Source: product document, section 24, row 2 -->

FR-203: If a staff member enters a wrong password 5 times in 15 minutes, then the access service shall lock the staff account for 30 minutes. <!-- Source: product document, section 24, row 3 -->

FR-204: If a staff member whose role is "desk" opens an administrator page, then the staff console shall display the message "You do not have access to this page". <!-- Source: product document, section 24, row 4 -->

FR-205: When an administrator deactivates a staff account, the access service shall end each staff session of the staff account. <!-- Source: product document, section 24, row 5 -->

FR-206: When a staff session has received no request for 30 minutes, the access service shall end the staff session. <!-- Source: product document, section 24, row 6 -->

FR-207: When a staff member changes the record of a member, the access service shall log the staff member, the member number, and the time of the change. <!-- Source: product document, section 24, row 7 -->

FR-208: Where the single sign-on module is installed, when a staff member signs in through the identity provider of the city, the access service shall create a staff session. <!-- Source: product document, section 24, row 8 -->

FR-209: If the staff console loses the connection to the lending service, then the staff console shall switch to offline mode. <!-- Source: product document, section 25, row 1 -->

FR-210: While the staff console is in offline mode, the staff console shall display the banner "Offline: checkouts are stored on this device". <!-- Source: product document, section 25, row 2 -->

FR-211: While the staff console is in offline mode, when a staff member scans a library card and a copy at a desk, the staff console shall store the checkout on the device. <!-- Source: product document, section 25, row 3 -->

FR-212: While the staff console is in offline mode, if a staff member scans a copy at a returns desk, then the staff console shall display the message "Returns are unavailable offline". <!-- Source: product document, section 25, row 4 -->

FR-213: When the staff console regains the connection to the lending service, the staff console shall send each stored checkout to the lending service in the order of the scans. <!-- Source: product document, section 25, row 5 -->

FR-214: If the lending service rejects a stored checkout, then the staff console shall add the stored checkout to the exceptions list with the reason for the rejection. <!-- Source: product document, section 25, row 6 -->

FR-215: When a branch manager opens the circulation report of a branch for a month, the reporting service shall return the number of loans, the number of returns, and the number of renewals of the branch in the month. <!-- Source: product document, section 26, row 1 -->

FR-216: When a branch manager opens the popular titles report for a period, the reporting service shall return the 50 titles with the greatest number of loans in the period. <!-- Source: product document, section 26, row 2 -->

FR-217: When a branch manager opens the overdue report of a branch, the reporting service shall return the loans of the branch that are more than 14 days overdue. <!-- Source: product document, section 26, row 3 -->

FR-218: When a branch manager opens the fees report of a branch for a month, the reporting service shall return the total of the fees added, the total of the fees paid, and the total of the fees waived at the branch in the month. <!-- Source: product document, section 26, row 4 -->

FR-219: When a branch manager opens the holds report of a branch for a month, the reporting service shall return the mean number of days from the creation of a hold to the status "ready" for the holds of the branch in the month. <!-- Source: product document, section 26, row 5 -->

FR-220: When a branch manager exports a report, the staff console shall download a CSV file with the rows of the report. <!-- Source: product document, section 26, row 6 -->

FR-221: When the 1st day of a month begins in UTC, the reporting service shall store the circulation totals of each branch for the month before. <!-- Source: product document, section 26, row 7 -->

FR-222: If a staff member whose role is not "branch manager" opens a report, then the reporting service shall reject the request. <!-- Source: product document, section 26, row 8 -->

FR-223: The reporting service shall not include the name of a member in a report. <!-- Source: product document, section 26, row 9 -->

FR-224: The reporting service shall not include the member number of a member in a report. <!-- Source: product document, section 26, row 10 -->

FR-225: When the holds service assigns a copy to a hold, the catalogue service shall set the status of the copy to "held". <!-- Source: review notes of 2026-05-12, item 1 -->

FR-226: If a member whose unpaid fees are more than 10 EUR books a slot, then the room booking service shall reject the booking. <!-- Source: review notes of 2026-05-12, item 2 -->

FR-227: When a member opts out of due-date reminders, the membership service shall store the opt-out of the member. <!-- Source: review notes of 2026-05-12, item 3 -->

FR-228: When a member opens the page of a title, the member web app shall display the number of waiting holds on the title. <!-- Source: review notes of 2026-05-12, item 4 -->

FR-229: When a staff member opens the record of a member, the access service shall log the staff member, the member number, and the time of the access. <!-- Source: review notes of 2026-05-12, item 5 -->

FR-230: If a member whose member account has the status "suspended" signs in, then the member web app shall display the message "Your account is suspended. Ask at the desk". <!-- Source: review notes of 2026-05-12, item 6 -->

FR-231: If a staff member scans a blocked library card at a desk, then the staff console shall display the message "This card is blocked". <!-- Source: review notes of 2026-05-12, item 7 -->

FR-232: When a member scans a copy that is on loan at a self-checkout kiosk in return mode, the self-checkout kiosk shall send a return request for the copy to the lending service. <!-- Source: review notes of 2026-05-12, item 8 -->

FR-233: When the fees service adds a fee to the unpaid fees of a member, the notification service shall send a fee notice with the amount and the reason to the member. <!-- Source: review notes of 2026-05-12, item 9 -->

FR-234: When a member signs out, the membership service shall end the member session. <!-- Source: review notes of 2026-05-12, item 10 -->

FR-235: When a staff member opens the record of a copy, the staff console shall display the status, the home branch, and the replacement price of the copy. <!-- Source: review notes of 2026-05-12, item 11 -->

FR-236: When the holds service rejects a hold, the member web app shall display the reason for the rejection. <!-- Source: review notes of 2026-05-12, item 12 -->

FR-237: When a staff member registers a resident at a desk with an identity document, the membership service shall create a member account with the status "active" and a confirmed postal address. <!-- Source: review notes of 2026-05-12, item 13 -->

FR-238: When a librarian closes a stocktake, the reporting service shall store the number of seen copies and the number of missing copies of the stocktake. <!-- Source: review notes of 2026-05-12, item 14 -->

FR-239: When the lending service receives a return request from a self-checkout kiosk, the lending service shall close the loan of the copy with the time of the return request as the return time. <!-- Source: review notes of 2026-05-12, item 15 -->

FR-240: When a staff member signs out, the access service shall end the staff session. <!-- Source: review notes of 2026-05-12, item 16 -->

FR-241: If an administrator closes a branch that is the home branch of at least one copy, then the branch directory service shall reject the closure. <!-- Source: review notes of 2026-05-12, item 17 -->

FR-242: Where the e-book module is installed, when a member opens the loans page, the member web app shall display the title and the end date of each digital loan of the member. <!-- Source: review notes of 2026-05-12, item 18 -->

Pending: Q-001, Q-002, Q-004.

## 4. Non-Functional Requirements

NFR-001: When a member submits a search text, the catalogue service shall return the first page of titles within 800 milliseconds of the submission for 95% of searches. <!-- Source: product document, section 1, row 12 -->

NFR-002: The member web app shall comply with WCAG 2.2 level AA. <!-- Source: product document, section 1, row 13 -->

NFR-003: When a member opens the page of a title, the member web app shall display the page within 2 seconds of the request for 95% of requests. <!-- Source: product document, section 1, row 14 -->

NFR-004: When the holds service sets the status of a hold to "ready", the notification service shall send the pickup notice within 5 minutes of the status change for 99% of holds. <!-- Source: product document, section 3, row 14 -->

NFR-005: When a staff member scans a copy at a desk, the lending service shall return the result of the checkout within 1 second of the scan for 99% of checkouts. <!-- Source: product document, section 4, row 13 -->

NFR-006: The self-checkout kiosk shall display the card prompt within 90 seconds of power-on. <!-- Source: product document, section 5, row 11 -->

NFR-007: The payment service shall comply with PCI DSS version 4.0. <!-- Source: product document, section 9, row 11 -->

NFR-008: The notification service shall send at least 50 notices per second. <!-- Source: product document, section 10, row 10 -->

NFR-009: When a member requests a copy of the personal data of the member, the membership service shall create the export file within 24 hours of the request. <!-- Source: product document, section 16, row 4 -->

NFR-010: The membership service shall store personal data in data centres in the European Union. <!-- Source: product document, section 16, row 5 -->

NFR-011: When a branch manager opens a report, the reporting service shall return the report within 5 seconds of the request for 95% of requests. <!-- Source: product document, section 26, row 11 -->

NFR-012: The lending service shall be available for at least 99.5% of each calendar month in UTC. <!-- Source: product document, section 27, row 1 -->

NFR-013: The catalogue service shall be available for at least 99.9% of each calendar month in UTC. <!-- Source: product document, section 27, row 2 -->

NFR-014: The staff console shall run on Chrome version 120 and later versions. <!-- Source: product document, section 27, row 3 -->

## 5. Open Questions

Q-001: How much is the fee for a ready hold that a member does not collect? <!-- Source: product document, section 3, row 16 -->

Q-002: How many uncollected ready holds, and in what time window, lead to the fee? <!-- Source: product document, section 3, row 16 -->

Q-003: Closed. Does a member under 14 years of age pay the card fee for a replacement card? Answer: yes, the card fee is the same for every member. <!-- Source: coverage gap in the card fee requirement -->

Q-004: What does the self-checkout kiosk do when the receipt printer has no paper? <!-- Source: product document, section 5, row 13 -->

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-04-20 | Not given. | Initial draft from the product document |
| 1.1 | 2026-05-04 | Not given. | Withdrew two requirements, one moved to an NFR; closed Q-003 |
| 1.2 | 2026-05-14 | Not given. | Added the requirements from the review notes of 2026-05-12 |

## 7. References

None given.
