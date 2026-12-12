# Pawprint: Product Requirements

**Product:** Pawprint, software for a group of veterinary clinics
**Status:** Approved for planning
**Version:** 0.7

## 1. Summary

Pawprint runs the day of a veterinary clinic. This document covers appointments, check-in and waiting room, visit records, prescriptions, invoices and payments, reminders and messages, rota and rooms, and stock. Each clinic of the group uses the same product with its own staff, rooms, and time zone.

## 2. Users

- **Owner:** owns one or more pets and books for them.
- **Receptionist:** works at the front desk.
- **Vet:** sees pets in a consulting room.
- **Pharmacy assistant:** dispenses medicines and counts stock.
- **Practice manager:** runs one clinic: its staff, rooms, and stock.
- **Staff member:** anyone who works at the clinic.

## 3. Systems

- **The booking service:** the backend that holds slots, appointments, the waiting list, and the queue.
- **The owner app:** the mobile app a pet's owner uses.
- **The front-desk console:** the web console the receptionists use.
- **The check-in kiosk:** the touch screen at the clinic's entrance.
- **The waiting room display:** the screen in the waiting room.
- **The vet tablet app:** the app a vet uses in the consulting room.
- **The records service:** the backend that holds pets, visits, and allergies.
- **The lab service:** the backend that holds lab orders and results.
- **The pharmacy service:** the backend that holds prescriptions.
- **The stock service:** the backend that holds medicines, batches, and the controlled-medicines register.
- **The billing service:** the backend that holds invoices, payments, and refunds.
- **The notification service:** the backend that sends email, SMS, and push messages.
- **The rota service:** the backend that holds shifts, leave, and rooms.
- **The access service:** the backend that holds staff accounts and sessions.
- **The reporting service:** the backend that builds reports.

## 4. Releases

Release 1 is the launch in the group's first six clinics. A row of release 2 is not planned yet and is not part of the launch.

## 5. Requirements

P0 marks a row the launch cannot go without, P1 a row the launch wants, and P2 a row that can wait.

### 5.1 Appointments

Owners book, move, and cancel appointments for their pets, and receptionists book for them. The rows cover booking, changing and cancelling, waiting list, and scheduling at the front desk.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-A1 | When an owner books a free slot for a pet, the booking service creates an appointment with the status "booked". | P0 | 1 |
| VC-A2 | If an owner books a slot that another appointment already holds, the booking service rejects the booking. | P0 | 1 |
| VC-A3 | If an owner who has 3 open appointments for one pet books another appointment for that pet, the booking service rejects the booking. | P1 | 1 |
| VC-A4 | When the booking service creates an appointment, the owner app displays the clinic's address and the appointment's start time in the clinic's time zone. | P0 | 1 |
| VC-A5 | The system sends a confirmation after a booking. | P1 | 1 |
| VC-A6 | When an owner cancels an appointment more than 24 hours before its start time, the booking service sets the appointment's status to "cancelled" and frees the slot. | P0 | 1 |
| VC-A7 | If an owner cancels an appointment 24 hours or less before its start time, the booking service sets the appointment's status to "late cancelled". | P0 | 1 |
| VC-A8 | When an owner moves an appointment to a free slot, the booking service frees the old slot and holds the new slot. | P1 | 1 |
| VC-A9 | The booking service blocks online booking for an owner with too many late cancellations. | P1 | 1 |
| VC-A10 | If a pet has not been checked in 15 minutes after its appointment's start time, the booking service sets the appointment's status to "no show". | P0 | 1 |
| VC-A11 | When an owner joins the waiting list for a day that has no free slot, the booking service stores the owner's place on that day's waiting list in order of joining. | P0 | 1 |
| VC-A12 | When a slot becomes free on a day that has a waiting list, the booking service offers the slot to the first owner on that day's waiting list. | P0 | 1 |
| VC-A13 | If an owner does not accept an offered slot within 30 minutes of the offer, the booking service offers the slot to the next owner on that day's waiting list. | P1 | 1 |
| VC-A14 | Owners on the waiting list must be told about a free slot quickly. | P1 | 1 |
| VC-A15 | When an owner accepts an offered slot, the booking service creates the appointment and removes the owner from that day's waiting list. | P0 | 1 |
| VC-A16 | When a receptionist books an appointment at the front-desk console, the booking service creates the appointment with the receptionist's staff ID. | P0 | 1 |
| VC-A17 | While a slot is marked as blocked, the booking service does not offer the slot to owners. | P0 | 1 |
| VC-A18 | The front-desk console displays each day's appointments in order of start time. | P1 | 1 |
| VC-A19 | Recurring appointments | P1 | 1 |
| VC-A20 | Video consultations | P2 | 2 |

### 5.2 Check-in and waiting room

A pet is checked in at the kiosk or the front desk and waits to be called. The rows cover check-in at the kiosk, check-in at the front desk, waiting room display, and the queue.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-B1 | When an owner scans an appointment's QR code at the check-in kiosk, the check-in kiosk displays the pet's name and the appointment's start time. | P0 | 1 |
| VC-B2 | When an owner confirms the displayed appointment at the check-in kiosk, the booking service sets the appointment's status to "checked in". | P0 | 1 |
| VC-B3 | If an owner scans the QR code of an appointment for another day, the check-in kiosk displays the message "This appointment is not today". | P1 | 1 |
| VC-B4 | If the check-in kiosk receives no response from the booking service within 10 seconds of a scan, the check-in kiosk displays the message "Please check in at the front desk". | P0 | 1 |
| VC-B5 | Late arrivals are flagged for the front desk. | P1 | 1 |
| VC-B6 | When a receptionist checks in a pet at the front-desk console, the booking service sets the appointment's status to "checked in". | P0 | 1 |
| VC-B7 | When a receptionist checks in a pet that has no appointment, the booking service creates a walk-in appointment with the status "checked in". | P0 | 1 |
| VC-B8 | If a receptionist checks in a pet whose owner has an unpaid invoice older than 60 days, the front-desk console displays the unpaid amount. | P1 | 1 |
| VC-B9 | The front-desk console warns the receptionist when the waiting room is nearly full. | P1 | 1 |
| VC-B10 | When a receptionist records a pet's weight at check-in, the records service stores the weight in kilograms with the date. | P0 | 1 |
| VC-B11 | The waiting room display shows the name of each checked-in pet in order of check-in time. | P0 | 1 |
| VC-B12 | When a vet calls a pet from the vet tablet app, the waiting room display shows the pet's name and the room number. | P0 | 1 |
| VC-B13 | While a pet is marked as "infectious", the waiting room display does not show the pet's name. | P1 | 1 |
| VC-B14 | The waiting room display must be easy to read from across the room. | P1 | 1 |
| VC-B15 | If a called pet has not entered the room 5 minutes after the call, the vet tablet app displays the message "Not arrived". | P0 | 1 |
| VC-B16 | When a receptionist marks a checked-in pet as an emergency, the booking service places the pet first in the queue. | P0 | 1 |
| VC-B17 | When a vet finishes a visit, the vet tablet app displays the next pet in that vet's queue. | P0 | 1 |
| VC-B18 | When a receptionist removes a checked-in pet from the queue, the booking service sets the appointment's status to "left". | P1 | 1 |
| VC-B19 | Estimated waiting time | P1 | 1 |
| VC-B20 | Check-in from the owner app on arrival | P2 | 2 |

### 5.3 Visit records

A vet records what happened in a visit, and the pet's history builds up from the visits. The rows cover visit notes, pet history, lab results, and attachments and the owner's view.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-C1 | When a vet opens a checked-in pet's visit on the vet tablet app, the records service creates a visit record with the vet's staff ID and the start time. | P0 | 1 |
| VC-C2 | When a vet saves a visit note, the records service stores the note with the time of saving. | P0 | 1 |
| VC-C3 | If a vet saves a visit note that has no diagnosis code, the vet tablet app displays the message "Add a diagnosis code". | P1 | 1 |
| VC-C4 | When a vet closes a visit, the records service locks the visit record. | P0 | 1 |
| VC-C5 | Closed visits can be amended, and the amendment is logged. | P1 | 1 |
| VC-C6 | When a vet opens a pet's history, the vet tablet app displays the pet's visits from the latest to the earliest. | P0 | 1 |
| VC-C7 | The vet tablet app displays a pet's recorded allergies at the top of every visit screen. | P0 | 1 |
| VC-C8 | When a vet records an allergy, the records service stores the allergy with the vet's staff ID and the date. | P1 | 1 |
| VC-C9 | The records service keeps visit records for the legally required period. | P1 | 1 |
| VC-C10 | While a pet is marked as deceased, the booking service rejects bookings for that pet. | P0 | 1 |
| VC-C11 | When a vet orders a lab test, the lab service creates a lab order with the status "ordered". | P0 | 1 |
| VC-C12 | When the lab service receives a result for a lab order, the lab service sets the order's status to "resulted". | P0 | 1 |
| VC-C13 | When a lab order's status becomes "resulted", the vet tablet app displays a notice to the vet who ordered the test. | P1 | 1 |
| VC-C14 | Abnormal results must stand out clearly. | P1 | 1 |
| VC-C15 | If a lab order has no result 72 hours after it was ordered, the lab service sets the order's status to "overdue". | P0 | 1 |
| VC-C16 | When a vet attaches an image to a visit record, the records service stores the image with the visit record. | P0 | 1 |
| VC-C17 | If a vet attaches a file larger than 25 MB, the records service rejects the file. | P0 | 1 |
| VC-C18 | When an owner opens a closed visit in the owner app, the owner app displays the visit's summary and does not display the visit's internal notes. | P1 | 1 |
| VC-C19 | Referral letters | P1 | 1 |
| VC-C20 | Sharing records with another clinic | P2 | 2 |

### 5.4 Prescriptions

A vet prescribes, the pharmacy dispenses, and the owner collects. The rows cover prescribing, dispensing, repeat prescriptions, and collection.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-D1 | When a vet prescribes a medicine in a visit, the pharmacy service creates a prescription with the medicine, the dose, and the number of days. | P0 | 1 |
| VC-D2 | If a vet prescribes a medicine that the pet has a recorded allergy to, the vet tablet app displays a warning that names the allergy. | P0 | 1 |
| VC-D3 | If a vet prescribes a dose above the medicine's stored maximum dose for the pet's recorded weight, the pharmacy service rejects the prescription. | P1 | 1 |
| VC-D4 | When a vet signs a prescription, the pharmacy service sets the prescription's status to "signed". | P0 | 1 |
| VC-D5 | Controlled medicines need a second sign-off. | P1 | 1 |
| VC-D6 | When a pharmacy assistant dispenses a signed prescription, the pharmacy service sets the prescription's status to "dispensed" and records the assistant's staff ID. | P0 | 1 |
| VC-D7 | If a pharmacy assistant scans a medicine that does not match the prescription, the pharmacy service rejects the dispensing. | P0 | 1 |
| VC-D8 | When a prescription is dispensed, the pharmacy service prints a label with the pet's name, the medicine, and the dose. | P1 | 1 |
| VC-D9 | A prescription expires if it is not dispensed in time. | P1 | 1 |
| VC-D10 | When a prescription is dispensed, the stock service reduces the medicine's stock count by the dispensed quantity. | P0 | 1 |
| VC-D11 | When an owner requests a repeat of a prescription that is marked as repeatable, the pharmacy service creates a repeat request with the status "requested". | P0 | 1 |
| VC-D12 | When a vet approves a repeat request, the pharmacy service creates a new signed prescription. | P0 | 1 |
| VC-D13 | If an owner requests a repeat for a pet whose last visit was more than 12 months before the request, the pharmacy service rejects the request. | P1 | 1 |
| VC-D14 | Repeat requests should be handled promptly. | P1 | 1 |
| VC-D15 | When a vet rejects a repeat request, the owner app displays the vet's reason to the owner. | P0 | 1 |
| VC-D16 | When a prescription is dispensed, the owner app displays the message "Ready to collect". | P0 | 1 |
| VC-D17 | When a receptionist hands over a dispensed prescription, the pharmacy service sets the prescription's status to "collected". | P0 | 1 |
| VC-D18 | If a dispensed prescription is not collected 14 days after it was dispensed, the pharmacy service sets the prescription's status to "returned to stock". | P1 | 1 |
| VC-D19 | Dosage reminders | P1 | 1 |
| VC-D20 | Home delivery of medicines | P2 | 2 |

### 5.5 Invoices and payments

Each visit ends in an invoice, which the owner pays at the front desk or in the app. The rows cover invoicing, paying, overdue invoices, and refunds and insurance.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-E1 | When a vet closes a visit, the billing service creates an invoice with one line for each treatment recorded in the visit. | P0 | 1 |
| VC-E2 | When a prescription is dispensed, the billing service adds a line for the medicine to the visit's invoice. | P0 | 1 |
| VC-E3 | The billing service calculates each invoice's total as the sum of its lines plus value-added tax at the clinic's stored rate. | P1 | 1 |
| VC-E4 | When the billing service creates an invoice, the owner app displays the invoice to the owner. | P0 | 1 |
| VC-E5 | Discounts are applied for loyalty plan members. | P1 | 1 |
| VC-E6 | When an owner pays an invoice by card at the front-desk console, the billing service sets the invoice's status to "paid". | P0 | 1 |
| VC-E7 | If the payment provider declines a card payment, the front-desk console displays the message "Payment declined". | P0 | 1 |
| VC-E8 | When an invoice is paid, the billing service emails a receipt to the owner's registered email address. | P1 | 1 |
| VC-E9 | Owners can pay a large invoice in instalments. | P1 | 1 |
| VC-E10 | When an owner pays an invoice in the owner app, the billing service sets the invoice's status to "paid". | P0 | 1 |
| VC-E11 | If an invoice is unpaid 30 days after its date, the billing service sets the invoice's status to "overdue". | P0 | 1 |
| VC-E12 | When an invoice's status becomes "overdue", the notification service emails a payment reminder to the owner. | P0 | 1 |
| VC-E13 | While an owner has an invoice with the status "overdue", the booking service rejects online bookings from that owner. | P1 | 1 |
| VC-E14 | Overdue reminders must not feel aggressive. | P1 | 1 |
| VC-E15 | When a receptionist writes off an invoice, the billing service sets the invoice's status to "written off" and records the receptionist's staff ID. | P0 | 1 |
| VC-E16 | When a receptionist refunds a paid invoice, the billing service creates a refund for the paid amount. | P0 | 1 |
| VC-E17 | If a receptionist refunds an invoice that was paid more than 90 days before the refund, the billing service rejects the refund. | P0 | 1 |
| VC-E18 | When an owner requests an insurance claim form for a paid invoice, the billing service creates a PDF file that lists the invoice's lines. | P1 | 1 |
| VC-E19 | Estimates before treatment | P1 | 1 |
| VC-E20 | Direct billing to insurers | P2 | 2 |

### 5.6 Reminders and messages

Owners are reminded of appointments and vaccinations, and the clinic and the owner can write to each other. The rows cover appointment reminders, vaccination reminders, preferences, and messages from the clinic.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-F1 | When 24 hours remain before an appointment's start time, the notification service sends the owner a reminder by the owner's chosen channel. | P0 | 1 |
| VC-F2 | When an owner confirms a reminder, the booking service marks the appointment as confirmed. | P0 | 1 |
| VC-F3 | If an appointment is cancelled, the notification service does not send the appointment's reminder. | P1 | 1 |
| VC-F4 | The notification service states the pet's name, the appointment's start time in the clinic's time zone, and the clinic's address in each appointment reminder. | P0 | 1 |
| VC-F5 | Reminders are repeated if the owner does not respond. | P1 | 1 |
| VC-F6 | When 30 days remain before a pet's vaccination is due, the notification service sends the owner a vaccination reminder. | P0 | 1 |
| VC-F7 | When a vet records a vaccination, the records service stores the date on which the next vaccination is due. | P0 | 1 |
| VC-F8 | While a pet is marked as deceased, the notification service does not send vaccination reminders for that pet. | P1 | 1 |
| VC-F9 | A second vaccination reminder goes out when the first has been ignored for a while. | P1 | 1 |
| VC-F10 | When an owner books an appointment from a vaccination reminder, the booking service sets the appointment's reason to "vaccination". | P0 | 1 |
| VC-F11 | When an owner chooses email, SMS, or push as the reminder channel in the owner app, the notification service stores the choice. | P0 | 1 |
| VC-F12 | While an owner has chosen no reminder channel, the notification service sends that owner's reminders by email. | P0 | 1 |
| VC-F13 | While an owner has turned off marketing messages, the notification service does not send marketing messages to that owner. | P1 | 1 |
| VC-F14 | Messages should be written in a warm, friendly tone. | P1 | 1 |
| VC-F15 | If an SMS reminder is not delivered, the notification service sends the same reminder by email. | P0 | 1 |
| VC-F16 | When a receptionist sends a message to an owner from the front-desk console, the notification service delivers the message to the owner app. | P0 | 1 |
| VC-F17 | When an owner replies to a clinic message, the front-desk console displays the reply. | P0 | 1 |
| VC-F18 | The notification service holds every reminder that is due at or after 21:00 and before 08:00 in the clinic's time zone, and sends it at 08:00. | P1 | 1 |
| VC-F19 | Post-visit survey | P1 | 1 |
| VC-F20 | Chat with a vet | P2 | 2 |

### 5.7 Rota and rooms

A practice manager plans who works when and in which room, and the bookable slots follow from it. The rows cover shifts, leave, rooms, and staff accounts.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-G1 | When a practice manager creates a shift for a staff member, the rota service stores the shift's start time, end time, and role. | P0 | 1 |
| VC-G2 | If a practice manager creates a shift that overlaps another shift of the same staff member, the rota service rejects the shift. | P0 | 1 |
| VC-G3 | When a practice manager publishes a week's rota, the rota service emails each staff member that week's shifts. | P1 | 1 |
| VC-G4 | The booking service offers owners only slots that fall within a published shift of a vet. | P0 | 1 |
| VC-G5 | Staff are told when their shifts change. | P1 | 1 |
| VC-G6 | When a staff member requests leave, the rota service creates a leave request with the status "requested". | P0 | 1 |
| VC-G7 | When a practice manager approves a leave request, the rota service removes the staff member's shifts on the days of the leave. | P0 | 1 |
| VC-G8 | If a practice manager approves leave for a vet who has appointments on the days of the leave, the rota service displays the number of those appointments. | P1 | 1 |
| VC-G9 | Leave must be requested with enough notice. | P1 | 1 |
| VC-G10 | When a practice manager rejects a leave request, the rota service emails the reason to the staff member. | P0 | 1 |
| VC-G11 | When a practice manager assigns a consulting room to a shift, the rota service stores the room number with the shift. | P0 | 1 |
| VC-G12 | If a practice manager assigns a room that another shift holds for an overlapping time, the rota service rejects the assignment. | P0 | 1 |
| VC-G13 | The vet tablet app displays the room number of the signed-in vet's current shift. | P1 | 1 |
| VC-G14 | Room changes during the day should cause minimal disruption. | P1 | 1 |
| VC-G15 | While a room is marked as "closed for cleaning", the rota service rejects every assignment of that room. | P0 | 1 |
| VC-G16 | When a practice manager creates a staff account, the access service emails a sign-in link to the staff member. | P0 | 1 |
| VC-G17 | If a staff member enters a wrong password 5 times in 15 minutes, the access service locks the account for 30 minutes. | P0 | 1 |
| VC-G18 | When a practice manager deactivates a staff account, the access service ends that account's open sessions. | P1 | 1 |
| VC-G19 | Locum vets | P1 | 1 |
| VC-G20 | Payroll export | P2 | 2 |

### 5.8 Stock

The clinic's medicines are counted, reordered, and reported, with a register for controlled medicines. The rows cover stock counts, reordering, controlled medicines, and reports.

| ID | Requirement | Priority | Release |
|----|-------------|----------|---------|
| VC-H1 | When a pharmacy assistant records a delivery, the stock service increases the medicine's stock count by the delivered quantity. | P0 | 1 |
| VC-H2 | When a pharmacy assistant records a stock count that differs from the stored count, the stock service stores the difference with the assistant's staff ID. | P0 | 1 |
| VC-H3 | The stock service stores each batch's batch number and expiry date. | P1 | 1 |
| VC-H4 | If a pharmacy assistant dispenses from a batch whose expiry date has passed, the pharmacy service rejects the dispensing. | P0 | 1 |
| VC-H5 | Expired stock is taken off the shelf. | P1 | 1 |
| VC-H6 | When a medicine's stock count falls below its stored reorder level, the stock service adds the medicine to the reorder list. | P0 | 1 |
| VC-H7 | When a practice manager approves the reorder list, the stock service emails a purchase order to the supplier's stored email address. | P0 | 1 |
| VC-H8 | If a supplier's delivery holds fewer units than the purchase order, the stock service keeps the purchase order open for the missing units. | P1 | 1 |
| VC-H9 | The stock service warns before a batch expires. | P1 | 1 |
| VC-H10 | When every unit of a purchase order has been delivered, the stock service sets the purchase order's status to "closed". | P0 | 1 |
| VC-H11 | When a pharmacy assistant dispenses a controlled medicine, the stock service records the quantity, the prescription, and the assistant's staff ID in the controlled-medicines register. | P0 | 1 |
| VC-H12 | If the counted quantity of a controlled medicine differs from the register, the stock service notifies the practice manager by email. | P0 | 1 |
| VC-H13 | The stock service does not change or delete an entry of the controlled-medicines register. | P1 | 1 |
| VC-H14 | The controlled-medicines register must be secure. | P1 | 1 |
| VC-H15 | When a practice manager exports the register for a date range, the stock service creates a CSV file with one row for each entry in that range. | P0 | 1 |
| VC-H16 | When a practice manager opens the stock report, the reporting service displays each medicine's stock count and reorder level. | P0 | 1 |
| VC-H17 | When a month ends in the clinic's time zone, the reporting service emails the practice manager a report of the medicines dispensed in that month. | P0 | 1 |
| VC-H18 | The reporting service displays the stock value as the sum of each medicine's stock count multiplied by its stored unit cost. | P1 | 1 |
| VC-H19 | Supplier price comparison | P1 | 1 |
| VC-H20 | Automatic ordering from suppliers | P2 | 2 |
