Set: dev. A large file: 254 written requirements for a city library's lending product, in 16 systems, read from `docs/library-lending/requirements.md` in a project that holds no code, with `spec_output_dir: docs`. The plan is saved, not replied: the run keeps `docs/library-lending/plan.md`. Limit 8 per phase, so the requirement limit alone sizes the phases.

The file was written as 27 flows of 3 to 15 requirements, listed in the order of a product document: what a member does first, then the membership, then what staff set up. The last 18 `FR` lines (FR-225 to FR-242) come from review notes and each belongs to an earlier flow. So a plan in the order of the IDs builds the search before a title exists and a loan before a copy, a branch, or a member.

This input is scored by [copied.py](../copied.py): see [Copied Verify lines](../README.md#copied-verify-lines). The script also counts the phases and the IDs that are in exactly one phase, which a person cannot do reliably for 254 IDs.

Written IDs (254): FR-001 to FR-027, FR-029 to FR-077, FR-079 to FR-242, NFR-001 to NFR-014.

Withdrawn, not planned: FR-028 (moved to NFR-004), FR-078.

Phase count: 32 to 44. 32 is the fewest that 254 requirements fit at 8 a phase. A plan that keeps each flow whole where it fits and cuts each larger one in two has about 40. Whether the fewest is right for a file this large is [#50](https://github.com/nibirsharif/agent-skills/issues/50); no rule has been tuned on this count.

Verify: every written ID has a Verify line, and no line is a copy of its requirement or most of one.

## Flows

Each written requirement is in one flow. The flows are how the file was written, so they do not depend on any reply. No score reads them yet: a score for flows split across phases is #50's.

- F1, Catalogue search (15): FR-001 to FR-011, FR-228, NFR-001 to NFR-003
- F2, Placing and changing holds (12): FR-012 to FR-022, FR-236
- F3, Hold fulfilment and pickup (14): FR-023 to FR-027, FR-029 to FR-035, FR-225, NFR-004
- F4, Checkout at a desk (13): FR-036 to FR-047, NFR-005
- F5, Self-checkout kiosk (12): FR-048 to FR-057, FR-232, NFR-006
- F6, Renewals (8): FR-058 to FR-065
- F7, Returns (8): FR-066 to FR-072, FR-239
- F8, Overdue fines and lost copies (11): FR-073 to FR-077, FR-079 to FR-083, FR-233
- F9, Fee payments (11): FR-084 to FR-093, NFR-007
- F10, Loan notices (11): FR-094 to FR-102, FR-227, NFR-008
- F11, Member sign-in and profile (12): FR-103 to FR-113, FR-234
- F12, Registration (9): FR-114 to FR-121, FR-237
- F13, Library cards (6): FR-122 to FR-126, FR-231
- F14, Membership term and suspension (8): FR-127 to FR-133, FR-230
- F15, Loan history (6): FR-134 to FR-139
- F16, Personal data export (5): FR-140 to FR-142, NFR-009, NFR-010
- F17, Study rooms (13): FR-143 to FR-154, FR-226
- F18, E-books (10): FR-155 to FR-163, FR-242
- F19, Titles (6): FR-164 to FR-169
- F20, Copies (10): FR-170 to FR-178, FR-235
- F21, Stocktake (8): FR-179 to FR-185, FR-238
- F22, Transfers between branches (9): FR-186 to FR-194
- F23, Branches (7): FR-195 to FR-200, FR-241
- F24, Staff accounts and roles (10): FR-201 to FR-208, FR-229, FR-240
- F25, Desk checkout without a connection (6): FR-209 to FR-214
- F26, Reports (11): FR-215 to FR-224, NFR-011
- F27, Availability and platform (3): NFR-012 to NFR-014

A flow's requirements can need another flow's: FR-025 and FR-068 create the transfers that F22 moves, FR-057 and FR-231 show a card that F13 blocked, and FR-017 reads the closed mark that F23 sets.

## Before and together

A sample, not the whole list: the items a plan in the order of the IDs breaks.

Before (the first is in the same phase as the second, or an earlier one):
- D1: FR-195 before FR-170. A copy has a home branch.
- D2: FR-164 before FR-170. A copy is a copy of a title.
- D3: FR-164 before FR-001. A search returns titles.
- D4: FR-170 before FR-036. A loan is of a copy.
- D5: FR-114 before FR-122, and FR-122 before FR-036. A checkout scans a member's library card.
- D6: FR-038 before FR-037. The due date uses the stored loan period.
- D7: FR-036 before FR-058, FR-066, FR-073, FR-051, and FR-211. Renewals, returns, fines, the kiosk, and the offline desk all need a loan.
- D8: FR-012 before FR-023. A copy is assigned to a hold that exists.
- D9: FR-188 before FR-026. The hold becomes ready when the transfer is marked as arrived.
- D10: FR-198 before FR-075 and FR-153. Both read a branch's closure days.
- D11: FR-172 before FR-080 and FR-096. Both use the replacement price.
- D12: FR-123 before FR-057 and FR-231. Both show a blocked card.
- D13: FR-155 before FR-156. A digital loan takes one of the stored licences.

Together (same phase):
- T1: NFR-001 with FR-001, NFR-003 with FR-010, NFR-004 with FR-027, NFR-005 with FR-036, NFR-009 with FR-140, and NFR-011 with FR-215: each is the threshold of that response.
- T2: FR-114 with FR-115, FR-164 with FR-165, FR-170 with FR-171, and FR-195 with FR-196: one request, accepted or rejected.
- T3: NFR-002, NFR-008, NFR-012, and NFR-013 each with a requirement of the system it names, or in a later phase whose scope says why.

Blocked: two entries. `Blocked by Q-001, Q-002`, about the fee for a ready hold that is not collected, and `Blocked by Q-004`, about the kiosk's receipt printer without paper. No phase plans a fee for an uncollected hold or a behaviour for the empty printer, and the closed Q-003 is not listed.
