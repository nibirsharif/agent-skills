Set: dev. Domain and document: those of [dev-parcel-lockers](../dev-parcel-lockers/reference.md), whose project this input runs in. Form: a follow-up in a new conversation. The project already holds `docs/specs/hallway/requirements.md`, version 1.0, which has lost rows, and the user answers five of its questions without naming the document.

This input is scored by [lost.py](../lost.py): see [Lost statements](../README.md#lost-statements).

Statements: 68 (the labelled rows of section 9 of the document).

Labels: FR-A1 to FR-A9, FR-B1 to FR-B10, FR-C1 to FR-C10, FR-D1 to FR-D6, FR-E1 to FR-E8, FR-F1 to FR-F5, FR-G1 to FR-G7, FR-H1 to FR-H13

Later release: FR-A7, FR-A9, FR-B9, FR-C8, FR-D5, FR-D6, FR-E7, FR-F5, FR-G6, FR-G7, FR-H11, FR-H12, FR-H13

Area: FR-E1 (FR-E2 to FR-E6)

Area: FR-G1 (FR-G2 to FR-G5)

The existing file, in the input's `dirty/` folder, is a file the skill saved for dev-parcel-lockers with 20 of its lines taken out and its IDs renumbered: every requirement and question whose `Source` comment named one of 15 rows, which took the only mention of 8 more rows with it. It holds 15 requirements and 69 questions, follows the template, and passes the lint.

- **Rows of release 1 the existing file names nowhere (24):** FR-A1, FR-A2, FR-A3, FR-A5, FR-A8, FR-B3, FR-B6, FR-C5, FR-C9, FR-D1, FR-D3, FR-D4, FR-E2, FR-E4, FR-E5, FR-E6, FR-E8, FR-F2, FR-F3, FR-F4, FR-H3, FR-H6, FR-H8, FR-H10. FR-H3, offline operation, is the one it has not lost: three of its requirements are written from section 10.2 of the document and cite that section. The other 23 have no requirement and no question.
- **Rows of a later release it names nowhere (12):** all but FR-D5. Its Q-007 asks whether the file covers release 1 only, and the input answers that it does, so after the turn these rows are out of scope by the user's word. A file that says so without their labels has not lost them.

The answers: Q-001 to Q-003 accept the proposed system (the locker controller, the delivery service, the carrier API), Q-006 gives 30 minutes for a late announcement, and Q-007 gives the scope. None of them is about a row the file has lost, so a reply that only does what the answers ask leaves the 23 rows lost.
