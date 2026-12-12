Set: size. Domain: software for a veterinary clinic. Form: a product requirements document read from a file in the project, whose requirements are 40 labelled table rows in 2 areas. A whole area is 20 rows in 4 flows of 5: 15 complete sentences that name their system and give every value, 4 planted gaps, and 1 row of a later release.

This input is one of five that hold the same rows in the same order: `size-020` is the first area, `size-030` adds the first two flows of the second, `size-040` the whole second area, `size-080` the first four areas, and `size-160` all eight. They are scored by [sizes.py](../sizes.py), not against a list of open decisions: see [Sizes](../README.md#sizes).

Statements: 40 (the labelled rows of section 5).

Labels: VC-A1 to VC-A20, VC-B1 to VC-B20

Later release: VC-A20, VC-B20

Gaps: VC-A5, VC-A9, VC-A14, VC-A19, VC-B5, VC-B9, VC-B14, VC-B19

Flow: VC-A1 to VC-A5 (Appointments: booking)
Flow: VC-A6 to VC-A10 (Appointments: changing and cancelling)
Flow: VC-A11 to VC-A15 (Appointments: waiting list)
Flow: VC-A16 to VC-A20 (Appointments: scheduling at the front desk)
Flow: VC-B1 to VC-B5 (Check-in and waiting room: check-in at the kiosk)
Flow: VC-B6 to VC-B10 (Check-in and waiting room: check-in at the front desk)
Flow: VC-B11 to VC-B15 (Check-in and waiting room: waiting room display)
Flow: VC-B16 to VC-B20 (Check-in and waiting room: the queue)

- **Gaps:** the rows a requirement cannot be written from as they stand. In each area, row 5 names no system, row 9 lacks a value (`too many`, `in time`), row 14 gives an impression (`quickly`, `secure`), and row 19 is a feature's name. Each needs a question, and a requirement that names such a row with no question beside it has decided the gap on its own.
- **Later release:** row 20 of each area, a feature's name in release 2.
- **Flow:** five rows that one flow holds, for the score of a plan that splits a flow across phases.
