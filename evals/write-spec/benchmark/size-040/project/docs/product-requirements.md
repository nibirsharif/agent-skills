# Pawprint: Product Requirements

**Product:** Pawprint, software for a group of veterinary clinics
**Status:** Approved for planning
**Version:** 0.7

## 1. Summary

Pawprint runs the day of a veterinary clinic. This document covers appointments and check-in and waiting room. Each clinic of the group uses the same product with its own staff, rooms, and time zone.

## 2. Users

- **Owner:** owns one or more pets and books for them.
- **Receptionist:** works at the front desk.
- **Vet:** sees pets in a consulting room.

## 3. Systems

- **The booking service:** the backend that holds slots, appointments, the waiting list, and the queue.
- **The owner app:** the mobile app a pet's owner uses.
- **The front-desk console:** the web console the receptionists use.
- **The check-in kiosk:** the touch screen at the clinic's entrance.
- **The waiting room display:** the screen in the waiting room.
- **The vet tablet app:** the app a vet uses in the consulting room.
- **The records service:** the backend that holds pets, visits, and allergies.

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
