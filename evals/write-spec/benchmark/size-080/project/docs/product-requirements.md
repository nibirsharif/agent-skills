# Pawprint: Product Requirements

**Product:** Pawprint, software for a group of veterinary clinics
**Status:** Approved for planning
**Version:** 0.7

## 1. Summary

Pawprint runs the day of a veterinary clinic. This document covers appointments, check-in and waiting room, visit records, and prescriptions. Each clinic of the group uses the same product with its own staff, rooms, and time zone.

## 2. Users

- **Owner:** owns one or more pets and books for them.
- **Receptionist:** works at the front desk.
- **Vet:** sees pets in a consulting room.
- **Pharmacy assistant:** dispenses medicines and counts stock.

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
