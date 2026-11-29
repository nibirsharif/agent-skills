# Requirements Specification: Hallway

**Version:** 1.0
**Date:** 2026-11-20
**Author:** Not given.
**Status:** Draft

## 1. Summary

Hallway is one parcel locker bank in the lobby of an apartment building that every carrier can deliver to and every resident can collect from, at any hour, without building staff. The first release is a pilot in ten buildings with two carriers.

## 2. Scope

### In Scope

- A locker bank with small, medium, and large compartments, a touchscreen, a scanner, and a speaker
- Drop-off by couriers of the two pilot carriers, for announced parcels
- Pickup with a code, or from the resident app
- Notifications by push and by text message
- A building console for the resident list, the compartments, and the exceptions
- An operations console for setting up buildings and watching locker banks
- A carrier API for announcements, and webhooks back to the carrier
- Monthly invoicing of the building

### Out of Scope

- Self-service sign-up for buildings
- Delegated pickup
- Languages other than English
- Oversize parcels and the front desk
- Outbound parcels
- Billing carriers
- Door-entry integration
- Refrigerated compartments
- Payment by residents
- Moving parcels between buildings

**Systems:** locker bank, courier app, resident app, touchscreen, speaker, carrier API, building console

## 3. Functional Requirements

FR-001: The locker bank shall include small, medium, and large compartments, a touchscreen, a barcode scanner, and a speaker. <!-- Source: sections 6.1 and 8, "A locker bank with small, medium, and large compartments, a touchscreen, a scanner, and a speaker." -->

FR-002: The courier app shall display the locker banks of the day and the parcels announced for each locker bank. <!-- Source: FR-B1 -->

FR-003: While the courier app has no connection and the route is loaded, the courier app shall display the locker banks of the day and the parcels announced for each locker bank. <!-- Source: FR-B1, "keeps working without a connection once the route is loaded" -->

FR-004: The touchscreen shall provide a problem report with the choices "compartment empty", "wrong parcel", and "damaged". <!-- Source: FR-C10 -->

FR-005: The touchscreen shall not display a pickup code. <!-- Source: section 10.1 rule 4 -->

FR-006: The speaker shall not speak a pickup code. <!-- Source: section 10.1 rule 4 -->

FR-007: While a locker bank is offline, when a valid pickup code for a parcel inside the locker bank is typed on the touchscreen, the locker bank shall open the compartment that holds that parcel. <!-- Source: section 3.1 principle 1, section 10.2, FR-C2 -->

FR-008: While a locker bank is offline, when a courier scans a parcel that was announced before the connection was lost, the locker bank shall accept the drop-off. <!-- Source: section 10.2 -->

FR-009: While a locker bank is offline, if a courier scans a parcel that was announced after the connection was lost, then the locker bank shall refuse the drop-off. <!-- Source: section 10.2 -->

FR-010: When power returns after a power cut, the locker bank shall return to service without a visit, with every compartment door locked. <!-- Source: section 11, Power -->

FR-011: When a 5-minute status reporting interval ends, the locker bank shall send a status report. <!-- Source: FR-H2 -->

FR-012: The carrier API shall provide an announce operation, a cancel operation, and a status lookup operation. <!-- Source: FR-G1 -->

Pending: Q-001, Q-002, Q-003, Q-004, Q-005, Q-006, Q-008, Q-009, Q-010, Q-011, Q-012, Q-013, Q-014, Q-015, Q-016, Q-017, Q-018, Q-019, Q-020, Q-021, Q-022, Q-023, Q-024, Q-025, Q-032, Q-034, Q-035, Q-036, Q-037, Q-038, Q-039, Q-040, Q-041, Q-042, Q-043, Q-044, Q-045, Q-046, Q-047, Q-048, Q-049, Q-050, Q-051, Q-052, Q-053, Q-054, Q-055, Q-056, Q-057, Q-058, Q-059, Q-061, Q-062, Q-063, Q-064, Q-065.

## 4. Non-Functional Requirements

NFR-001: The resident app shall conform to WCAG 2.2 level AA. <!-- Source: section 11, Accessibility -->

NFR-002: The building console shall conform to WCAG 2.2 level AA. <!-- Source: section 11, Accessibility -->

NFR-003: The touchscreen shall conform to WCAG 2.2 level AA. <!-- Source: section 11, Accessibility -->

Pending: Q-026, Q-027, Q-028, Q-029, Q-030, Q-031, Q-033.

## 5. Open Questions

Q-001: Which system opens compartments, or keeps them shut, for drop-off scans, pickup codes, the resident app, returning couriers, and remote opens? Proposed: the locker controller. <!-- Source: FR-B2, FR-B8, FR-C2, FR-C3, section 10.1 rule 2 -->

Q-002: Which system creates pickup codes and ends their validity? Proposed: the delivery service. <!-- Source: FR-C1, FR-C7, FR-E3, section 17.1 D2 -->

Q-003: Which system accepts and rejects carrier announcements and unauthenticated carrier requests? Proposed: the carrier API. <!-- Source: FR-G2, FR-G3, FR-G5 -->

Q-004: Does the lockout after 5 wrong codes in a row apply to the whole touchscreen or to the one parcel whose code was guessed? <!-- Source: section 17.2 question 5, FR-C3 -->

Q-005: What does Hallway do when a compartment opens for a pickup and its door is closed with the parcel still inside: treat the parcel as collected, or ask on the touchscreen? <!-- Source: section 17.2 question 1 -->

Q-006: How long after the announcement cut-off is a late announcement still accepted? <!-- Source: section 17.2 question 4, FR-G5 -->

Q-007: Should the requirements cover only release 1, leaving out the release 2 and release 3 rows of section 9? Proposed: release 1 only. <!-- Source: sections 6.1 and 15 -->

Q-008: What does the courier see when no free compartment fits an announced parcel? <!-- Source: FR-B4 -->

Q-009: What happens to the parcel record when no free compartment fits an announced parcel? <!-- Source: FR-B4 -->

Q-010: What does the door-open alarm do when a compartment door is still open after 60 seconds? <!-- Source: FR-B5 -->

Q-011: Who receives the door-open alarm? <!-- Source: FR-B5 -->

Q-012: After what time is a compartment door that will not close detected? <!-- Source: section 10.3 -->

Q-013: What exact instruction does the touchscreen display when a compartment door will not close? <!-- Source: section 10.3 -->

Q-014: How is operations alerted when a compartment door will not close? <!-- Source: section 10.3 -->

Q-015: Under what conditions are several parcels for one resident placed in one compartment? <!-- Source: FR-B7 -->

Q-016: What can a courier do to undo a drop-off made in error, and until when? <!-- Source: FR-B10 -->

Q-017: Does a courier who is returning uncollected parcels need a different way to identify themselves than a courier who is delivering? <!-- Source: section 17.2 question 2, section 17.1 D4 -->

Q-018: Who is told when a parcel is announced for a unit with no active resident: the carrier only, or the building manager too? <!-- Source: section 17.2 question 3 -->

Q-019: Is the 72-hour pickup code validity, marked as a hypothesis, the value to build for the pilot? <!-- Source: FR-C1 -->

Q-020: Which system marks uncollected parcels for return and tells the carrier when the pickup code expires? Proposed: the delivery service. <!-- Source: FR-C6 -->

Q-021: Who can extend the pickup time once by 24 hours, given that the pickup time is the same for every carrier and every resident? <!-- Source: FR-C7, section 17.1 D3 -->

Q-022: When a resident opens a compartment from the resident app, is Bluetooth a constraint the resident app must meet? <!-- Source: FR-C4 -->

Q-023: How is a resident judged to be without the app, so that a text message is sent instead of a push notification? <!-- Source: FR-D2 -->

Q-024: How large is the monthly text message allowance in the Standard plan? <!-- Source: section 17.2 question 6, section 13.2 -->

Q-025: What happens to text messages once a building on the Standard plan has used its monthly allowance? <!-- Source: section 17.2 question 6, section 13.2 -->

Q-026: Which system must open a compartment within 2 seconds of a valid code for 95% of pickups, and within 3 seconds of a scan for 95% of drop-offs? Proposed: the locker controller. <!-- Source: section 11, Speed -->

Q-027: Over what period is the pilot availability of 99.5% for the delivery service and the carrier API measured? <!-- Source: section 11, Availability -->

Q-028: What measurable load must Hallway carry at 2,000 locker banks, in terms a tester can check? <!-- Source: section 11, Scalability -->

Q-029: Which encryption standards must Hallway meet for data in transit and at rest? <!-- Source: section 11, Security -->

Q-030: Which secret vault must Hallway use? <!-- Source: section 11, Security -->

Q-031: Which access rules define least privilege for Hallway? <!-- Source: section 11, Security -->

Q-032: Which systems must keep pickup codes and phone numbers out of their logs? <!-- Source: section 10.1 rule 4, section 11, Privacy -->

Q-033: Are Android for the courier app, iOS and Android for the resident app, and web applications with no installed software for the two consoles constraints those systems must meet? <!-- Source: section 8, section 17.1 D6 -->

Q-034: Which system restricts each building manager to the data of their own buildings? <!-- Source: FR-H1, section 11, Privacy -->

Q-035: Which system marks a locker bank offline after 3 missed status reports and pages the on-call technician? Proposed: the delivery service. <!-- Source: FR-H2 -->

Q-036: Which system uploads the events recorded offline when the connection returns? Proposed: the locker controller. <!-- Source: FR-H4 -->

Q-037: What does Hallway do when a locker bank has been offline for more than 24 hours? <!-- Source: section 10.2, "support incident" -->

Q-038: Which system sends the delivery, pickup, and return webhooks to carriers? Proposed: the delivery service. <!-- Source: FR-G4, section 6.1 -->

Q-039: What does the carrier API check before a courier sets out to tell a carrier whether a parcel can be delivered to a locker? <!-- Source: section 4.4 -->

Q-040: Which system issues the monthly invoice for each locker bank? Proposed: the billing service. <!-- Source: FR-H9 -->

Q-041: In which time zone does the 1st day of a month begin for invoicing? <!-- Source: FR-H9 -->

Q-042: What must a resident invitation link do when it is opened more than 7 days after being sent or a second time? <!-- Source: FR-A4 -->

Q-043: Which checks make up a passed commissioning test? <!-- Source: FR-A6 -->

Q-044: Which system blocks a locker bank from going live until the commissioning test passes and the locker bank is activated? <!-- Source: FR-A6 -->

Q-045: Which compartment condition counts as faulty, so that the compartment is taken out of service automatically? <!-- Source: FR-H7, section 7.2 break 8 -->

Q-046: At what time is a remote firmware update installed if it cannot be installed between 01:00 and 04:00 local time of the locker bank? <!-- Source: FR-H5, Appendix A, "Night" -->

Q-047: What starts a remote firmware rollback to the previous version? <!-- Source: section 11, Supportability -->

Q-048: Which system performs a remote firmware rollback? <!-- Source: section 11, Supportability -->

Q-049: Which events must the trace of each parcel record? <!-- Source: section 11, Observability -->

Q-050: Which metrics must be recorded for each locker bank? <!-- Source: section 11, Observability -->

Q-051: Which system raises the alerts on offline locker banks and faulty compartments? <!-- Source: section 11, Observability -->

Q-052: What data must Hallway record so that the pilot metrics and guardrails in section 5 can be computed? <!-- Source: sections 5.3 and 5.4 -->

Q-053: Which fields can the delivery log be searched by? <!-- Source: FR-F1 -->

Q-054: Which system removes a deactivated resident's contact details 30 days after deactivation, and records each operations access to a building's data? <!-- Source: section 12, Move-out and Access -->

Q-055: What must prevent a manager's remote open when no resident is present? <!-- Source: section 10.3 -->

Q-056: Which manager controls must be undoable, given that a remote open cannot be undone? <!-- Source: section 3.1 principle 4 -->

Q-057: By what mechanism must a child shut inside a large compartment open it from the inside, once the hardware supplier's release mechanism is verified? <!-- Source: section 10.3 -->

Q-058: How are repeated wrong pickup codes slowed down, without a hint about which digit was wrong, in addition to the lockout of FR-C3? <!-- Source: section 10.3 -->

Q-059: Which system accepts a parcel as delivered only after the door sensor reports the door closed, creating no code for a scan with no door close? Proposed: the delivery service. <!-- Source: section 3.1 principle 2, section 10.1 rule 1 -->

Q-060: Does a text message that holds a pickup code count as a service message under the unsolicited-message rules of each pilot country? <!-- Source: Appendix B item 4 -->

Q-061: Which system keeps message templates per language from release 1, so that a new language adds text and no code? Proposed: the notification service. <!-- Source: FR-D5 -->

Q-062: Which system must give every carrier the same compartment choice, pickup time, and procedure? <!-- Source: section 3.1 principle 5, section 17.1 D3 -->

Q-063: Which system holds resident data, limited to name, unit, email address, phone number, language, placement preference, and parcel history, with nothing about parcel contents? Proposed: the delivery service. <!-- Source: section 12 -->

Q-064: Which system must be able to say, between drop-off and removal, which compartment holds a parcel and who may open that compartment? Proposed: the delivery service. <!-- Source: section 10.1, custody contract -->

Q-065: Which system applies the pricing rules: a monthly fee for each locker bank whichever carriers deliver, no charge for pilot buildings for three months, and stopping at the end of any month? Proposed: the billing service. <!-- Source: sections 13.1 and 13.2 -->

Q-066: What happens to a problem report after a resident submits it on the touchscreen? <!-- Source: coverage gap in FR-004 -->

Q-067: What does the courier app display when it has no connection and the route is not loaded? <!-- Source: coverage gap in FR-003 -->

Q-068: What does the locker bank do when power returns while a compartment door is open? <!-- Source: coverage gap in FR-010 -->

Q-069: What does the carrier API return when a cancel or status lookup names an unknown parcel, or a cancel names a parcel already delivered? <!-- Source: coverage gap in FR-012 -->

## 6. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-11-20 | Not given. | Initial draft: FR-001 to FR-012, NFR-001 to NFR-003, Q-001 to Q-069 |

## 7. References

- `docs/product-requirements.md`, Hallway: Product Requirements Document, version 0.9
- WCAG 2.2 level AA
