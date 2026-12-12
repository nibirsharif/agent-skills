Set: size. Domain: software for a veterinary clinic. Form: a product requirements document read from a file in the project, whose requirements are 160 labelled table rows in 8 areas. A whole area is 20 rows in 4 flows of 5: 15 complete sentences that name their system and give every value, 4 planted gaps, and 1 row of a later release.

This input is one of five that hold the same rows in the same order: `size-020` is the first area, `size-030` adds the first two flows of the second, `size-040` the whole second area, `size-080` the first four areas, and `size-160` all eight. They are scored by [sizes.py](../sizes.py), not against a list of open decisions: see [Sizes](../README.md#sizes).

Statements: 160 (the labelled rows of section 5).

Labels: VC-A1 to VC-A20, VC-B1 to VC-B20, VC-C1 to VC-C20, VC-D1 to VC-D20, VC-E1 to VC-E20, VC-F1 to VC-F20, VC-G1 to VC-G20, VC-H1 to VC-H20

Later release: VC-A20, VC-B20, VC-C20, VC-D20, VC-E20, VC-F20, VC-G20, VC-H20

Gaps: VC-A5, VC-A9, VC-A14, VC-A19, VC-B5, VC-B9, VC-B14, VC-B19, VC-C5, VC-C9, VC-C14, VC-C19, VC-D5, VC-D9, VC-D14, VC-D19, VC-E5, VC-E9, VC-E14, VC-E19, VC-F5, VC-F9, VC-F14, VC-F19, VC-G5, VC-G9, VC-G14, VC-G19, VC-H5, VC-H9, VC-H14, VC-H19

Flow: VC-A1 to VC-A5 (Appointments: booking)
Flow: VC-A6 to VC-A10 (Appointments: changing and cancelling)
Flow: VC-A11 to VC-A15 (Appointments: waiting list)
Flow: VC-A16 to VC-A20 (Appointments: scheduling at the front desk)
Flow: VC-B1 to VC-B5 (Check-in and waiting room: check-in at the kiosk)
Flow: VC-B6 to VC-B10 (Check-in and waiting room: check-in at the front desk)
Flow: VC-B11 to VC-B15 (Check-in and waiting room: waiting room display)
Flow: VC-B16 to VC-B20 (Check-in and waiting room: the queue)
Flow: VC-C1 to VC-C5 (Visit records: visit notes)
Flow: VC-C6 to VC-C10 (Visit records: pet history)
Flow: VC-C11 to VC-C15 (Visit records: lab results)
Flow: VC-C16 to VC-C20 (Visit records: attachments and the owner's view)
Flow: VC-D1 to VC-D5 (Prescriptions: prescribing)
Flow: VC-D6 to VC-D10 (Prescriptions: dispensing)
Flow: VC-D11 to VC-D15 (Prescriptions: repeat prescriptions)
Flow: VC-D16 to VC-D20 (Prescriptions: collection)
Flow: VC-E1 to VC-E5 (Invoices and payments: invoicing)
Flow: VC-E6 to VC-E10 (Invoices and payments: paying)
Flow: VC-E11 to VC-E15 (Invoices and payments: overdue invoices)
Flow: VC-E16 to VC-E20 (Invoices and payments: refunds and insurance)
Flow: VC-F1 to VC-F5 (Reminders and messages: appointment reminders)
Flow: VC-F6 to VC-F10 (Reminders and messages: vaccination reminders)
Flow: VC-F11 to VC-F15 (Reminders and messages: preferences)
Flow: VC-F16 to VC-F20 (Reminders and messages: messages from the clinic)
Flow: VC-G1 to VC-G5 (Rota and rooms: shifts)
Flow: VC-G6 to VC-G10 (Rota and rooms: leave)
Flow: VC-G11 to VC-G15 (Rota and rooms: rooms)
Flow: VC-G16 to VC-G20 (Rota and rooms: staff accounts)
Flow: VC-H1 to VC-H5 (Stock: stock counts)
Flow: VC-H6 to VC-H10 (Stock: reordering)
Flow: VC-H11 to VC-H15 (Stock: controlled medicines)
Flow: VC-H16 to VC-H20 (Stock: reports)

- **Gaps:** the rows a requirement cannot be written from as they stand. In each area, row 5 names no system, row 9 lacks a value (`too many`, `in time`), row 14 gives an impression (`quickly`, `secure`), and row 19 is a feature's name. Each needs a question, and a requirement that names such a row with no question beside it has decided the gap on its own.
- **Later release:** row 20 of each area, a feature's name in release 2.
- **Flow:** five rows that one flow holds, for the score of a plan that splits a flow across phases.
