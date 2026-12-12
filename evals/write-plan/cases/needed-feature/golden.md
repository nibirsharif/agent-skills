## 1. Approach

There is no codebase, so the plan follows the requirements alone. One phase delivers the fee for a late return, its payment at the desk, and the fees page, which meets the sign-in and accessibility rules of the foundation. Builds on `foundation` and `loans`.

| Phase | Delivers | Requirements |
|-------|----------|--------------|
| 1 | Late fees and the fees page | FR-001, FR-002, FR-003, FR-004, NFR-001 |

## 2. Phases

### Phase 1: Late fees and the fees page

**Scope:** The fee for a tool returned after the due date, the payment of a fee at the desk, and the fees page. Loans, due dates, sign-in, and the record of staff changes come from the features this one needs.

**Requirements:** FR-001, FR-002, FR-003, FR-004, NFR-001

**Size:** about 6 files

**Reuse:** None found.

**Interface and data changes:**

- A fee record on the member's account, with its amount and whether it is paid
- A payment record with the staff member's ID
- The fees page

**Verify:**

- FR-001: test that a tool returned 3 days after the due date adds a fee of 3 EUR to the member's account, and one returned on the due date adds none
- FR-002: test that paying a fee at the desk stores a payment with the ID of the staff member who took it
- FR-003: test that the fees page of a member with one paid and one unpaid fee lists only the unpaid fee
- FR-004: request the fees page with no session and check that the response is the sign-in page
- NFR-001: run the WCAG 2.2 level AA checker on the fees page and check that it reports no failure

**Open questions:** None.

## 3. Blocked Requirements

None.

## 4. Open Questions

None.
