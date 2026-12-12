# Tool library: product requirements

A neighbourhood tool library lends tools to its members. Members and staff use one web app. The library is in one place: every date in this document is a day in the Europe/Amsterdam time zone, and a loan is due on a day, not at a time of day.

## Users

- **Member:** a resident who borrows tools.
- **Staff member:** a volunteer who runs the desk.

## Systems

- **The web app:** every page that members and staff use.
- **The loan service:** the backend that holds tools, loans, reservations, and fees.
- **The notification service:** the backend that sends email.

## Releases

Release 1 opens the library in one neighbourhood. Release 2 is not planned yet.

## Requirements

### General

These hold for every part of the product.

| ID | Requirement | Release |
|----|-------------|---------|
| TL-01 | If a visitor who is not signed in requests a page other than the sign-in page, the web app displays the sign-in page. | 1 |
| TL-02 | Each page of the web app complies with WCAG 2.2 level AA. | 1 |
| TL-03 | When a staff member changes a record, the loan service stores the staff member's ID and the time of the change with the record. | 1 |

### Catalogue

| ID | Requirement | Release |
|----|-------------|---------|
| TL-04 | When a staff member adds a tool with a name, a category, and a condition, the loan service creates a tool record with the status "available". | 1 |
| TL-05 | If a staff member adds a tool with a name that another tool record of the same category holds, the loan service rejects the tool. | 1 |
| TL-06 | When a member searches the catalogue for a word, the web app displays the tools whose name contains the word. | 1 |
| TL-07 | When a member opens the page of a tool, the web app displays the tool's name, category, condition, and status. | 1 |
| TL-08 | When a staff member marks a tool as under repair, the loan service sets the tool's status to "under repair". | 1 |
| TL-09 | While a tool's status is "under repair", the web app does not display the borrow button on the tool's page. | 1 |
| TL-10 | When a staff member retires a tool, the loan service sets the tool's status to "retired". | 1 |
| TL-11 | Tool photos | 1 |

### Loans

| ID | Requirement | Release |
|----|-------------|---------|
| TL-12 | When a member borrows a tool whose status is "available", the loan service creates a loan with a due date 7 days after the day of the loan and sets the tool's status to "on loan". | 1 |
| TL-13 | If a member who has at least 5 open loans borrows a tool, the loan service rejects the loan. | 1 |
| TL-14 | If a member who has an unpaid fee borrows a tool, the loan service rejects the loan. | 1 |
| TL-15 | When a member renews a loan, the loan service moves the loan's due date 7 days later. | 1 |
| TL-16 | If a member renews a loan that has been renewed at least 2 times, the loan service rejects the renewal. | 1 |
| TL-17 | When a member opens the loans page, the web app displays the member's open loans in order of due date, the earliest first. | 1 |
| TL-18 | When a member reserves a tool whose status is "on loan", the loan service stores the member's place in the tool's reservation queue in order of reserving. | 1 |
| TL-19 | Members with too many late returns cannot reserve tools. | 1 |
| TL-20 | When a staff member opens the desk page, the web app displays the loans that are due on that day. | 1 |
| TL-21 | When the loan service creates a loan, the notification service emails the loan's due date to the member. | 1 |

### Returns and fees

| ID | Requirement | Release |
|----|-------------|---------|
| TL-22 | When a staff member records the return of a tool, the loan service closes the tool's loan. | 1 |
| TL-23 | If a tool is returned after its loan's due date, the loan service adds a fee of 1 EUR for each day after the due date to the member's account. | 1 |
| TL-24 | When a staff member records a returned tool as undamaged, the loan service sets the tool's status to "available". | 1 |
| TL-25 | When a staff member records a returned tool as damaged, the loan service sets the tool's status to "under repair". | 1 |
| TL-26 | When a member pays a fee at the desk, the loan service records the payment with the staff member's ID. | 1 |
| TL-27 | When a member opens the fees page, the web app displays the member's unpaid fees. | 1 |
| TL-28 | The system sends a reminder before a loan is due. | 1 |
| TL-29 | On the day after a loan's due date, the notification service emails the tool's name and the loan's due date to the member. | 1 |
| TL-30 | Loans between partner libraries | 2 |
| TL-31 | Reminders by SMS | 2 |
