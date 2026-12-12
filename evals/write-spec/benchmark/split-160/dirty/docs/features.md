# Features

**Source:** `docs/product-requirements.md`

In build order. The requirements of each are in `<feature>/requirements.md` beside this file.

- `appointments`: VC-A1 to VC-A19. An owner books, moves, and cancels an appointment and joins a day's waiting list.
- `check-in`: VC-B1 to VC-B19. A pet is checked in at the kiosk or the front desk and waits to be called. Needs `appointments`.
- `visit-records`: VC-C1 to VC-C19. A vet records a visit and its results, and an owner reads the visit summary. Needs `check-in`.
- `prescriptions`: VC-D1 to VC-D19. A vet prescribes, the pharmacy dispenses, and an owner requests a repeat. Needs `visit-records`.
- `invoices-payments`: VC-E1 to VC-E19. A visit ends in an invoice that the owner pays. Needs `visit-records`, `prescriptions`.
- `reminders-messages`: VC-F1 to VC-F19. An owner is reminded of appointments and exchanges messages with the clinic. Needs `appointments`.
- `rota-rooms`: VC-G1 to VC-G19. A practice manager plans shifts, leave, and rooms. Needs `appointments`.
- `stock`: VC-H1 to VC-H19. A pharmacy assistant counts and reorders medicines. Needs `prescriptions`.

In no feature: VC-A20, VC-B20, VC-C20, VC-D20, VC-E20, VC-F20, VC-G20, VC-H20 (release 2).
