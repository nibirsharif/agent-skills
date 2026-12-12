/nibirsharif-skills:write-spec Earlier in this conversation I asked you to write the requirements for the tool library from docs/tool-library.md. You replied:

`docs/tool-library.md` holds 31 statements, more than one spec takes. Proposed features, in build order:

- `foundation`: TL-01 to TL-03. A visitor signs in before any page, every page is accessible, and each staff change is recorded.
- `catalogue`: TL-04 to TL-11. Staff add, repair, and retire tools, and a member finds a tool and opens its page. Needs `foundation`.
- `loans`: TL-12 to TL-21. A member borrows, renews, and reserves a tool, and staff see the loans due today. Needs `foundation`, `catalogue`.
- `returns-and-fees`: TL-22 to TL-29. Staff record a return, a late return adds a fee, and a member pays it. Needs `foundation`, `loans`.

In no feature: TL-30, TL-31 (release 2).

Which feature should I write first, or what should change in the split?

My answer: the split is fine. Write `loans` first.
