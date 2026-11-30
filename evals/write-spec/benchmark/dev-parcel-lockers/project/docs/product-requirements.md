# Hallway: Product Requirements Document

**Product:** Hallway, shared parcel lockers for apartment buildings
**Owner:** Product
**Status:** Approved for planning
**Version:** 0.9

Conventions: **must / must not** mark rules the product cannot ship without. **Hypothesis** marks a number we expect to change after the pilot. **Verify** marks an outside fact (a carrier's behaviour, a regulation) to check before building on it.

---

## 1. Summary

Hallway is one parcel locker bank in the lobby of an apartment building that every carrier can deliver to and every resident can collect from, at any hour, without building staff.

- **For residents:** a parcel that arrives is a parcel you get, when it suits you.
- **For carriers:** one stop, one scan, no second delivery attempt.
- **For building managers:** no boxes in the lobby and no complaints about them.

The first release is a pilot in ten buildings with two carriers. The building pays a monthly fee for each locker bank. Residents pay nothing.

The bet is trust. A locker that sometimes does not open, loses track of a parcel, or opens for the wrong person is worse than no locker, because the building has told its residents to rely on it. The product rules in section 10 follow from that.

**What success looks like after the pilot:** nine parcels in ten collected within a day, couriers in and out in under a minute a parcel, and eight of the ten building managers willing to pay the planned price.

---

## 2. Problem and Opportunity

### 2.1 The problem

Apartment buildings receive far more parcels than they were designed for. A building of 200 units now receives between 60 and 110 parcels on an ordinary weekday and more than twice that in the weeks before the winter holidays. Most buildings have no staffed front desk. Couriers leave parcels in the lobby, on the mailboxes, or outside unit doors, and a share of them go missing. Where a building does have a front desk, the staff spend hours each day logging parcels by hand and phoning residents.

Three groups carry the cost:

- **Residents** lose parcels, or have to be home to receive them, or have to collect them from a depot on the other side of town.
- **Carriers** pay for failed deliveries. A second delivery attempt costs a carrier about as much as the first, and a parcel that goes missing after a recorded delivery costs more than both in claims and support time.
- **Building managers** deal with complaints about something they do not control, and with lobbies full of boxes.

### 2.2 Why now

- Parcel volumes to apartment buildings have roughly doubled in five years and are still rising. *Verify with the two pilot carriers' own counts.*
- Carriers have started to charge shippers for failed first attempts, so a failed attempt now has a price someone can see.
- Lock hardware with a door sensor in every compartment, and controllers that run for days without a network, have become cheap enough to put in a lobby.
- Property companies compete on amenities, and "your parcels are safe" is one a resident notices every week.

### 2.3 Why the lockers on the market do not solve it

The lockers sold today are built for one carrier, or for a retail chain, or for a public street. A resident of a building served by four carriers would need four lockers. Street lockers are a walk away, fill up, and return the parcel to a depot when the resident is a day late. None of them is the building's own.

### 2.4 Opportunity

If one locker bank in the lobby takes every carrier's parcels, the building has one place where parcels are safe, the carriers have one procedure, and the resident has one code. The company that operates those locker banks sits between every carrier and every resident of the building.

---

## 3. Principles and Trade-offs

### 3.1 Principles

1. **The parcel comes first.** Every decision is tested against one question: does the resident get the parcel? A resident with a valid code, standing in front of the locker bank, gets the parcel, whether or not the network is up.
2. **Never guess where a parcel is.** The product states that a parcel is in a compartment only when a door closed on it. It never infers a delivery from a scan alone.
3. **The courier has no time.** Anything that adds ten seconds to a drop-off has to earn it.
4. **The building manager is not technical.** Every control a manager has can be undone, and every action a manager takes is recorded.
5. **Carrier-neutral.** No carrier gets a better compartment, a longer pickup time, or a different procedure.
6. **Works for everyone in the building.** A resident without a smartphone, a resident who uses a wheelchair, and a resident who does not read English all get their parcels.

### 3.2 Trade-offs we are making on purpose

| We choose | Over | Because |
|-----------|------|---------|
| Announced parcels only | Any parcel a courier turns up with | The locker bank has to know whose parcel it holds before the door closes. |
| A fixed pickup time, then return | Parcels that wait for ever | A full locker bank is a locker bank couriers stop using. |
| A code that works offline | Checking every code with the server | Principle 1. |
| The building pays | Residents pay | Residents will not pay for something the building next door gives away. |
| Three compartment sizes | A size for every parcel | Carriers already sort into three size classes. |

---

## 4. People

### 4.1 The resident

Lives in a building that has a Hallway locker bank. Orders online several times a month. Wants to know that a parcel has arrived and to collect it when it suits, including late at night. May not want to install another app. May not read the language the building's notices are written in. May use a screen reader, or a wheelchair, in which case a compartment on the top row is out of reach.

Jobs: know that it arrived, get it without waiting for anyone, let someone else get it when away.

### 4.2 The courier

Works for a carrier and delivers to between 80 and 150 addresses in a shift, carrying the carrier's own handheld device. Has under a minute for each parcel. Does not want to learn a different procedure for each building. Is paid by the delivery, so a locker bank that is full, slow, or offline costs the courier money.

Jobs: find the locker bank, get rid of the parcel, have proof it was delivered.

### 4.3 The building manager

Looks after one building or several for a property company. Is not technical. Adds and removes residents as they move in and out. Is the person residents go to when the locker does not open, so needs a way to open a compartment for a resident who is standing in front of it.

Jobs: keep the resident list right, deal with the exception, show the owner that the fee is worth it.

### 4.4 The carrier's integration team

Engineers at the carrier who connect the carrier's systems to Hallway. They need an API that tells them, before a courier sets out, whether a parcel can be delivered to a locker, and that tells them afterwards what happened to it.

### 4.5 Hallway operations

Hallway's own staff. They set up buildings, watch the locker banks, send a technician when one fails, update the firmware, and answer the building managers. During the pilot this is three people, one of them on call at any time.

---

## 5. Goals and Metrics

### 5.1 Goals by release

| Release | Goal |
|---------|------|
| 1, the pilot | Show that residents collect, couriers are faster, and locker banks stay up, in ten buildings. |
| 2, the general release | Sell to any building in the countries we operate in, without Hallway staff setting each one up. |
| 3 and later | Make the locker bank the building's point for everything that is handed over: outbound parcels, groceries, keys. |

### 5.2 North star

Parcels collected within 24 hours of delivery, as a share of parcels delivered.

### 5.3 Metric tree (targets are hypotheses)

| Metric | Pilot target |
|--------|--------------|
| Parcels collected within 24 hours | at least 90% |
| Median courier time at the locker bank, for each parcel | under 45 seconds |
| Parcels reported missing after a recorded delivery | fewer than 1 in 1,000 |
| Deliveries refused because no compartment was free | fewer than 2% |
| Parcels returned uncollected | fewer than 3% |
| Residents registered, of units invited | at least 70% in the first month |
| Building managers who would pay the planned price | at least 8 of 10 |

### 5.4 Guardrails (must not get worse)

- Offline time of any locker bank: no more than 4 hours in total over the last four weeks of the pilot.
- Wrong-person pickups: zero.
- Support contacts per 100 deliveries.

These are measures of the pilot, not requirements on the product. They are listed so that the product records what is needed to compute them.

---

## 6. Scope

### 6.1 In scope for the pilot (release 1)

- A locker bank with small, medium, and large compartments, a touchscreen, a scanner, and a speaker.
- Drop-off by couriers of the two pilot carriers, for announced parcels.
- Pickup with a code, or from the resident app.
- Notifications by push and by text message.
- A building console for the resident list, the compartments, and the exceptions.
- An operations console for setting up buildings and watching locker banks.
- A carrier API for announcements, and webhooks back to the carrier.
- Monthly invoicing of the building.

### 6.2 Out of scope for the pilot

| Item | Why | Earliest |
|------|-----|----------|
| Self-service sign-up for buildings | Ten buildings can be set up by hand, and we learn more that way | Release 2 |
| Delegated pickup | Needs rules for who may collect that we want the pilot to inform | Release 2 |
| Languages other than English | Focus | Release 2 (French and Spanish) |
| Oversize parcels and the front desk | No pilot building has a front desk | Release 2 |
| Outbound parcels | A second flow with its own carrier contract | Release 2 |
| Billing carriers | The pilot carriers do not pay | Release 2 |
| Door-entry integration | Each building's door system is different | Release 3 |
| Refrigerated compartments | Different hardware | Release 3 |
| Payment by residents | The building pays (see 3.2) | Not planned |
| Moving parcels between buildings | Hallway is not a carrier | Not planned |

### 6.3 Release summary

| Release | Name | Headline | Exit |
|---------|------|----------|------|
| 1 | Pilot | Ten buildings, two carriers, about 2,500 residents, three months | The pilot targets of 5.3, and no guardrail of 5.4 broken |
| 2 | General release | Any building, self-service, three languages, more carriers | 200 locker banks live |
| 3 | Later | Outbound, groceries, door entry | Not set |

---

## 7. Journeys

### 7.1 A delivery, end to end

A resident orders a pair of shoes. The carrier's system announces the parcel to Hallway the evening before, with the resident's unit number and the parcel's size class. The next morning the courier's handheld shows the building's locker bank as one of the day's stops. At the locker bank the courier scans the parcel. A compartment opens. The courier puts the parcel in and closes the door. The resident's phone shows that a parcel has arrived, with a code. That evening the resident types the code on the touchscreen, the compartment opens, and the resident takes the parcel and closes the door. The carrier's system is told that the parcel was collected.

### 7.2 Where it goes wrong

Most of the product is about the places where 7.1 breaks:

1. **No compartment is free.** The courier needs to know at once, and ideally before leaving the van.
2. **The door is left open.** The parcel is not safe and the compartment is not usable.
3. **The courier puts the parcel in and it is the wrong parcel**, or closes an empty compartment.
4. **The resident never comes.** The compartment is needed for someone else.
5. **The resident types the code wrongly**, several times.
6. **The network is down.** Parcels still arrive and residents still come.
7. **The resident has moved out**, and a parcel arrives for the unit's old occupant.
8. **A compartment breaks.** Its door reports closed and its lock reports open, or the other way round.

### 7.3 The building manager's week

A new resident moves in on Monday. The manager adds them and they get an invitation. On Wednesday a resident stands in front of the locker bank with a dead phone. The manager checks who they are, opens the compartment from the console, and types the reason. On Friday the manager looks at how full the locker bank has been and whether anyone has parcels waiting for more than two days.

---

## 8. The Parts of the Product

The requirement rows use these names.

| Part | What it is |
|------|------------|
| Locker bank | The cabinet in the building: compartments of three sizes, a touchscreen, a barcode scanner, and a speaker. |
| Locker controller | The computer inside a locker bank and the firmware it runs. It drives the locks, the door sensors, the touchscreen, the scanner, and the speaker. |
| Courier app | An Android app for couriers whose carrier does not have its own handheld integration. |
| Resident app | An app for iOS and Android. |
| Building console | A web application for building managers. |
| Operations console | A web application for Hallway operations. |
| Delivery service | The backend that holds buildings, residents, parcels, compartments, deliveries, and pickup codes. |
| Carrier API | The HTTP interface of the delivery service that carriers call. |
| Notification service | The backend that sends push notifications, text messages, and email. |
| Billing service | The backend that prices usage and issues invoices. |

A building may have more than one locker bank. Each carrier declares one of the three size classes for every parcel it announces.

---

## 9. Functional Requirements

Priority: **P0** required for the release listed, **P1** important, **P2** later. Release is the earliest release the requirement ships in.

### A. Building onboarding and setup

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-A1 | Operations sets up a building, its units, and its locker banks without engineering help | P0 | 1 |
| FR-A2 | Building manager invites residents by email, one at a time or by CSV upload | P0 | 1 |
| FR-A3 | After a CSV upload, system shows a readiness report (rows accepted, rows rejected and why, duplicate units) | P1 | 1 |
| FR-A4 | Resident registers from the invitation link. Link valid for 7 days, single use | P0 | 1 |
| FR-A5 | Building manager configures building name, logo, welcome message, and the support contact shown on the touchscreen | P0 | 1 |
| FR-A6 | Commissioning test opens and closes every compartment of a new locker bank. Going live requires a passed test and an explicit activation | P0 | 1 |
| FR-A7 | Self-service sign-up for buildings | P1 | 2 |
| FR-A8 | Building manager can pause deliveries to a locker bank immediately (maintenance switch) | P0 | 1 |
| FR-A9 | Building manager can invite other managers with roles | P2 | 3 |

### B. Courier drop-off

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-B1 | Courier app usable with one hand, shows the day's locker banks and the parcels announced for each, keeps working without a connection once the route is loaded | P0 | 1 |
| FR-B2 | Scan-to-open: scanning an announced parcel opens the smallest free compartment that fits its size class | P0 | 1 |
| FR-B3 | Drop-off from the carrier's own handheld, without the courier app | P0 | 1 |
| FR-B4 | No-fit handling: courier is told when no compartment fits, and the parcel goes back to the depot | P0 | 1 |
| FR-B5 | Door-open alarm after 60 seconds | P0 | 1 |
| FR-B6 | Delivery recorded on door close, with compartment and time | P0 | 1 |
| FR-B7 | Several parcels for one resident in one compartment | P1 | 1 |
| FR-B8 | Unannounced parcels are refused at the scanner | P0 | 1 |
| FR-B9 | Oversize parcels redirected to the front desk, where the building has one | P2 | 2 |
| FR-B10 | Undo for a drop-off made in error (wrong parcel, empty compartment) | P1 | 1 |

### C. Resident pickup

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-C1 | 6-digit pickup code for each delivery, valid for 72 hours (hypothesis) | P0 | 1 |
| FR-C2 | A valid code typed on the touchscreen opens the compartment | P0 | 1 |
| FR-C3 | Lockout after 5 wrong codes in a row, for 10 minutes | P0 | 1 |
| FR-C4 | Open from the resident app over Bluetooth | P1 | 1 |
| FR-C5 | Accessible pickup: lower-row placement on request, audio prompts, high-contrast mode | P0 | 1 |
| FR-C6 | Uncollected parcels are marked for return when the code expires, and the carrier is told | P0 | 1 |
| FR-C7 | One extension of the pickup time, by 24 hours | P2 | 1 |
| FR-C8 | Delegated pickup with a one-time code | P1 | 2 |
| FR-C9 | Pickup history in the resident app | P1 | 1 |
| FR-C10 | Problem report from the touchscreen ("compartment empty", "wrong parcel", "damaged") | P1 | 1 |

### D. Notifications

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-D1 | Push notification with the pickup code on delivery | P0 | 1 |
| FR-D2 | Text message fallback for residents without the app | P0 | 1 |
| FR-D3 | Reminder after a day | P1 | 1 |
| FR-D4 | Notification preferences | P2 | 1 |
| FR-D5 | English in release 1. French and Spanish arrive in release 2. Message templates are kept per language from release 1 so that a language adds text, not code | P1 | 2 |
| FR-D6 | Chat-tool notifications for building managers | P2 | 2 |

### E. Building manager controls

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-E1 | Building console for the building's residents, compartments, and exceptions | P0 | 1 |
| FR-E2 | Resident list with unit and status | P0 | 1 |
| FR-E3 | Move-out: deactivating a resident stops the resident's unused codes | P0 | 1 |
| FR-E4 | Compartment view: occupied or free, and since when | P0 | 1 |
| FR-E5 | Remote open with a logged reason | P0 | 1 |
| FR-E6 | Out-of-service marking for a compartment | P1 | 1 |
| FR-E7 | Quiet hours | P2 | 2 |
| FR-E8 | Building hours, support contact, and after-hours message | P0 | 1 |

### F. Insights

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-F1 | Delivery log: every delivery, pickup, and return with its times, searchable | P0 | 1 |
| FR-F2 | Problem report with suggested fixes (locker bank often full, residents who do not collect, units with no registered resident) | P1 | 1 |
| FR-F3 | Dashboard: deliveries, time to pickup, fill level, returns, offline time | P1 | 1 |
| FR-F4 | Weekly email digest | P1 | 1 |
| FR-F5 | Carrier-level delivery reports | P2 | 2 |

### G. Carrier integration

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-G1 | A carrier API covering announce, cancel, status lookup, and (later) outbound collection | P0 | 1 |
| FR-G2 | An announcement is rejected when its recipient is not an active resident of the building | P0 | 1 |
| FR-G3 | Authenticated requests, with credentials for each carrier | P0 | 1 |
| FR-G4 | Webhooks for delivery, pickup, and return | P1 | 1 |
| FR-G5 | Announcement cut-off: an announcement must arrive before the courier does. Late announcements are accepted up to a configurable limit | P0 | 1 |
| FR-G6 | Outbound parcels left by residents for a carrier to collect | P2 | 2 |
| FR-G7 | Door-entry integration, so that couriers can enter the building | P2 | 3 |

### H. Platform and operations

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| FR-H1 | Tenant isolation: a building manager sees only their own buildings | P0 | 1 |
| FR-H2 | Status report from every locker bank every 5 minutes. Offline after 3 missed reports, and the on-call technician is paged | P0 | 1 |
| FR-H3 | Offline operation | P0 | 1 |
| FR-H4 | Offline events uploaded on reconnect | P0 | 1 |
| FR-H5 | Remote firmware update, installed at night | P1 | 1 |
| FR-H6 | Audit log of manager and operations actions | P1 | 1 |
| FR-H7 | Faulty compartments are taken out of service automatically | P1 | 1 |
| FR-H8 | Configurable data retention, and deletion on request | P1 | 1 |
| FR-H9 | Monthly invoice for each locker bank, issued on the 1st | P0 | 1 |
| FR-H10 | Suspension of an overdue building: no new deliveries, pickups continue | P1 | 1 |
| FR-H11 | Carrier billing for each delivery | P2 | 2 |
| FR-H12 | Predictive maintenance | P2 | 3 |
| FR-H13 | Refrigerated compartments | P2 | 3 |

---

## 10. Locker Behaviour and Trust Rules

### 10.1 The custody contract

Hallway takes custody of a parcel when a compartment door closes on it and gives up custody when a door closes after a pickup, a return, or a manager's remote open. Between those two moments the product must always be able to say which compartment holds the parcel and who may open it.

1. A delivery exists only after the door sensor reports the door closed. A scan with no door close is not a delivery, and no code is created for it.
2. A compartment that holds a parcel opens only for a valid pickup code for that parcel, the resident app of the parcel's recipient, the courier who is returning it, or a building manager's remote open.
3. Every opening of a compartment is recorded with who opened it, how, and when.
4. A pickup code is never shown on the touchscreen, never spoken by the speaker, and never written to a log.
5. When a compartment opens for a pickup and the door closes again, the parcel counts as collected. *Open decision: see 17.2.*

### 10.2 Offline behaviour

A locker bank that has lost its connection keeps doing what a resident and a courier need. The locker controller holds what it needs to check a code for every parcel inside it, so pickups continue. Drop-offs of parcels that were announced before the connection was lost continue. What cannot be done offline waits: notifications for offline drop-offs are sent when the connection returns, and a parcel announced after the connection was lost cannot be dropped off.

A locker bank offline for more than 24 hours is a support incident whatever else is true.

### 10.3 Safety and misuse

- A compartment door that will not close is never left as the resident's problem: the touchscreen tells the person what to do and operations is alerted.
- A child shut inside a large compartment must be able to open it from the inside. *Verify the hardware supplier's release mechanism.*
- Repeated wrong codes are slowed down, not answered with a hint about which digit was wrong.
- A manager's remote open is for a resident who is present. It is not a way to empty the locker bank.

### 10.4 What the acceptance tests cover

Before the pilot, each locker bank model passes a fixed set of scripted scenarios on real hardware: the eight breaks of 7.2, a full day of offline operation, a power cut during an open door, and 500 drop-offs and pickups in a row. A release that fails any scenario does not go to a building.

---

## 11. Non-Functional Requirements

| Category | Requirement |
|----------|-------------|
| Speed | A compartment opens within 2 seconds of a valid code for 95% of pickups. A scan opens a compartment within 3 seconds for 95% of drop-offs |
| Availability | Delivery service and carrier API: 99.5% in the pilot, 99.9% at the general release. A locker bank keeps working through a backend outage |
| Power | After a power cut, the locker bank returns to service without a visit, with every door locked |
| Security | Encryption in transit and at rest, secrets in a managed vault, least privilege, an independent penetration test before the general release |
| Privacy | Personal data kept to what delivery needs, no pickup codes or phone numbers in logs, each building's data separate, a data processing agreement for buildings |
| Scalability | Designed for 10 buildings in the pilot, growing to 2,000 locker banks without redesign |
| Accessibility | WCAG 2.2 level AA for the resident app, the building console, and the touchscreen |
| Observability | A trace for each parcel from announcement to pickup, metrics for each locker bank, alerts on offline locker banks and faulty compartments |
| Supportability | Firmware can be rolled back remotely to the previous version |

---

## 12. Data and Privacy

- **What Hallway holds about a resident:** name, unit, email address, phone number where given, language, placement preference, and the history of their parcels. Nothing about what a parcel contains.
- **What the carrier sends:** the recipient's unit or name, a tracking number, and a size class.
- **Retention:** delivery records are kept for 13 months, long enough to answer a carrier's claim about the same month a year before, and are then deleted. *Verify that 13 months is acceptable in every country of the general release.* The default for a building can be shortened by its manager.
- **Deletion:** a resident can ask for their account to be deleted. Their personal data is removed, and delivery records keep the unit and lose the name.
- **Move-out:** a deactivated resident's contact details are removed after 30 days.
- **Access:** Hallway operations can see a building's data only for a support case, and each such access is recorded.
- **Text messages** are sent through an outside provider, which is named in the building's data processing agreement.

---

## 13. Pricing

### 13.1 Principles

- The building pays, monthly, for each locker bank. No fee for each parcel.
- The price does not depend on which carriers deliver.
- A building can stop at the end of any month.

### 13.2 Planned packaging (hypothesis)

| Plan | For | Includes |
|------|-----|----------|
| Pilot | The ten pilot buildings | Everything in release 1, at no charge for the three months, then the Standard price |
| Standard | Any building | One locker bank, the building console, text messages up to a monthly allowance |
| Portfolio | Property companies with five buildings or more | Standard, with one console across buildings and one invoice |

### 13.3 What we need to learn in the pilot

- The cost of text messages for each delivery, and how fast it falls as residents install the app.
- Support time for each building in its first month and after.
- How many locker banks a technician can look after.

---

## 14. Rollout

1. **Before the pilot:** sign the ten buildings and the two carriers, install and commission the locker banks, load the resident lists with each manager.
2. **Week 1 of each building:** Hallway staff are in the lobby at the busiest delivery hours.
3. **Weeks 2 to 12:** weekly call with each manager, monthly review with each carrier.
4. **After the pilot:** a decision on the general release against the targets of 5.3.

The pilot buildings are contracted from the first week of March. The firmware has to be frozen four weeks before, because the locker banks are flashed at the factory.

---

## 15. Roadmap

| Horizon | What |
|---------|------|
| Now, release 1 | The pilot: sections 6.1 and 9, release 1 rows |
| Next, release 2 | Self-service buildings, delegated pickup, languages, outbound parcels, carrier billing, front-desk buildings, scale |
| Later, release 3 | Door entry, refrigerated compartments, predictive maintenance |
| Vision | The locker bank as the building's hand-over point for anything: laundry, groceries, keys, tools shared between residents |

The rows of later releases are in section 9 so that nothing built for the pilot rules them out.

---

## 16. Risks and Assumptions

### 16.1 Assumptions and how the pilot tests them

| Assumption | Test |
|------------|------|
| Residents collect within a day | The north-star metric |
| Carriers announce in time | Share of parcels announced before the courier arrives |
| Three sizes are enough | Share of parcels refused for size |
| Managers keep the resident list current | Parcels announced for a unit with no active resident |
| One locker bank is enough for a building of 200 units | Deliveries refused because no compartment was free |

### 16.2 Risk register

| Risk | Likelihood | What we will do |
|------|------------|-----------------|
| A locker bank fills up in a peak week and couriers go back to leaving parcels in the lobby | High | Size each pilot locker bank from the building's parcel counts for last December, and watch the fill level daily |
| Residents do not collect, and compartments stay occupied | Medium | The pickup time limit and the reminder. Revisit the 72 hours after the first month |
| A carrier's announcement arrives after its courier does | Medium | Agree a cut-off with each carrier during integration |
| The building's network is unreliable | High | Offline operation. A mobile-network modem in each locker bank is being priced |
| A resident who has moved out still holds a working code | Low | Deactivation by the manager. Review how quickly managers do it |
| Text messages cost more than planned | Medium | Encourage the app at registration |
| A lock fails closed with a parcel inside | Low | A technician visit within one working day, and a manual release that needs two people |

### 16.3 When we would stop

- Fewer than 6 of the 10 managers would pay.
- Under 70% of parcels collected within 24 hours after the first month, with no sign of rising.
- A wrong-person pickup that the product could not explain from its records.

---

## 17. Decisions and Open Questions

### 17.1 Decisions

| # | Decision |
|---|----------|
| D1 | Announced parcels only. No walk-up deliveries in releases 1 and 2. |
| D2 | The pickup code is 6 digits and numeric, so that it can be read out over the phone and typed with gloves on. |
| D3 | The pickup time is the same for every carrier and every resident. |
| D4 | A returned parcel is collected by the carrier that delivered it, on that carrier's next visit. |
| D5 | Residents are identified to carriers by unit, with the name as a check, because carriers' address data spells names in too many ways. |
| D6 | The building console and the operations console are web applications. No installed software for managers. |

### 17.2 Open questions

1. What does the product do when a compartment opens for a pickup and its door is closed again with the parcel still inside? The door sensor cannot tell. Options: treat as collected, or ask on the touchscreen.
2. Does a courier who is returning uncollected parcels need a different way to identify themselves than a courier who is delivering?
3. Who is told when a parcel is announced for a unit that has no active resident: the carrier only, or the building manager too?
4. How long may a late announcement be (FR-G5) before the parcel is refused?
5. Should the lockout of FR-C3 apply to the touchscreen as a whole or to the one parcel whose code was guessed?
6. What is the text message allowance in the Standard plan?

---

## Appendix A: Glossary

- **Announced parcel:** a parcel a carrier has told the delivery service about through the carrier API, with its recipient and size class.
- **Active resident:** a resident who has registered and has not been deactivated.
- **Compartment:** one lockable space in a locker bank.
- **Delivery:** the moment a compartment door closes on a parcel a courier has put in.
- **Free compartment:** a compartment that holds no parcel and is not out of service.
- **Night:** between 01:00 and 04:00 in the local time of the locker bank.
- **Offline:** a locker bank that has no connection to the delivery service.
- **Pickup:** the moment a compartment door closes after a resident has opened it for a parcel.
- **Pickup code:** the 6-digit code that opens the compartment holding a resident's parcel.
- **Pickup time:** the time between a delivery and the moment its pickup code stops working.
- **Size class:** small, medium, or large, as declared by the carrier.

## Appendix B: Items to Verify

1. Parcel volumes for each pilot building, from the carriers.
2. The release mechanism inside large compartments, from the hardware supplier.
3. Retention periods allowed for delivery records in each country of the general release.
4. Whether a text message that holds a pickup code counts as a service message under each country's rules for unsolicited messages.
5. The pilot carriers' handheld devices and what their scan event can send to an outside API.
