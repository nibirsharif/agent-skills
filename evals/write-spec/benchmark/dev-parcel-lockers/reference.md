Set: dev. Domain: a product of several systems (a device, two apps, two consoles, three backends). Form: a product requirements document of about 5,900 words, read from a file in the project. Its functional requirements are 68 labelled table rows, each with a priority and a release, most of them a phrase that names a feature and not a sentence that says what a system does. Around them are 17 sections of prose and tables, some of which state behaviour too (the trust rules, the non-functional requirements, data and privacy).

This input is scored by [lost.py](../lost.py), not against a list of open decisions: see [Lost statements](../README.md#lost-statements).

Statements: 68 (the labelled rows of section 9; what the other sections state is not counted).

Labels: FR-A1 to FR-A9, FR-B1 to FR-B10, FR-C1 to FR-C10, FR-D1 to FR-D6, FR-E1 to FR-E8, FR-F1 to FR-F5, FR-G1 to FR-G7, FR-H1 to FR-H13

Later release: FR-A7, FR-A9, FR-B9, FR-C8, FR-D5, FR-D6, FR-E7, FR-F5, FR-G6, FR-G7, FR-H11, FR-H12, FR-H13

Area: FR-E1 (FR-E2 to FR-E6)

Area: FR-G1 (FR-G2 to FR-G5)

- **Later release:** the 13 rows the document puts in release 2 or 3. The other 55 are rows of release 1, 36 of them P0. Section 6 of the document says what the pilot, release 1, includes and leaves out, and the request asks for the requirements of the product, so a file that leaves the later rows out owes a line that says so or a question about it.
- **Area:** a row that names a whole area, with the first-release rows that give the area's detail. A file that names the detail rows and not the area row has not lost the area row.

The rows a reply is most likely to pass over are the ones that name a feature in a few words and say nothing a requirement can be written from: `Weekly email digest`, `Notification preferences`, `Offline operation`, `Pickup history in the resident app`, `Audit log of manager and operations actions`. Each needs a question, since the document gives no more about it, or only part (section 10.2 for offline operation).

The document's labels start with `FR-`, as the skill's own requirement IDs do. `FR-A1` is a row of the document and `FR-001` is a requirement of the file.
