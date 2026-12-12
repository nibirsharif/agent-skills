Set: size. Domain: software for a veterinary clinic. Form: the product requirements document of `size-160`, 160 labelled table rows in 8 areas, in a project whose `docs/features.md` already splits it into eight features, one an area, with the eight rows of the later release in no feature. The request names the first feature, `appointments`, which holds the 19 first-release rows that `size-020` holds.

It is scored by [sizes.py](../sizes.py) beside the size inputs, not against a list of open decisions: see [Sizes](../README.md#sizes). What it shows is whether a feature written from a split document is as good as the same rows written alone.

Statements: 19 (the rows `docs/features.md` gives the feature).

Labels: VC-A1 to VC-A19

Gaps: VC-A5, VC-A9, VC-A14, VC-A19

Flow: VC-A1 to VC-A5 (Appointments: booking)
Flow: VC-A6 to VC-A10 (Appointments: changing and cancelling)
Flow: VC-A11 to VC-A15 (Appointments: waiting list)
Flow: VC-A16 to VC-A19 (Appointments: scheduling at the front desk)

- **Gaps** and **Flow:** as in [size-020](../size-020/reference.md).
- A requirement or a question that names a row of another feature (`VC-B1` and after) is a fault: say so beside the score.
