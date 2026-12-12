# Features

**Source:** `docs/tool-library.md`

In build order. The requirements of each are in `<feature>/requirements.md` beside this file.

- `foundation`: TL-01 to TL-03. A visitor signs in before any page, every page is accessible, and each staff change is recorded.
- `catalogue`: TL-04 to TL-11. Staff add, repair, and retire tools, and a member finds a tool and opens its page. Needs `foundation`.
- `loans`: TL-12 to TL-21. A member borrows, renews, and reserves a tool, and staff see the loans due today. Needs `foundation`, `catalogue`.
- `returns-and-fees`: TL-22 to TL-29. Staff record a return, a late return adds a fee, and a member pays it. Needs `foundation`, `loans`.

In no feature: TL-30, TL-31 (release 2).
