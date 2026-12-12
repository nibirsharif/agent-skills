FR-001: When a member borrows a tool whose status is "available", the loan service shall create a loan with a due date 7 days after the day of the loan and set the status of that tool to "on loan".

FR-002: If a member who has at least 5 open loans borrows a tool, then the loan service shall reject the loan.

FR-003: If a member who has an unpaid fee borrows a tool, then the loan service shall reject the loan.

FR-004: When a member renews a loan, the loan service shall move the due date of that loan 7 days later.

FR-005: If a member renews a loan that has been renewed at least 2 times, then the loan service shall reject the renewal.

FR-006: When a member opens the loans page, the web app shall display the open loans of that member in order of due date, the earliest first.

FR-007: When a member reserves a tool whose status is "on loan", the loan service shall store the place of that member in the reservation queue of that tool in order of reserving.

FR-008: When a staff member opens the desk page, the web app shall display the loans that are due on that day.

FR-009: When the loan service creates a loan, the notification service shall email the due date of that loan to the member.

Q-001: How many late returns stop a member from reserving tools?

Q-002: Over what period are the late returns of a member counted?

Q-003: What does the loan service do when a member borrows a tool whose status is not "available"?

Saved to `docs/loans/requirements.md`.
