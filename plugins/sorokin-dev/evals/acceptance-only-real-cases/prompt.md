---
description: A tiny change where most of the usual edge cases cannot happen. The skill should not pad the list.
expected_outcome: A few criteria, about the year on the page and the change of year. Nothing about permissions, empty data or repeated actions.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

What are the acceptance criteria for this? Interview mode: full.

The footer of our public site says "© 2024 Acme" because the year is typed in by hand and everyone forgets it. It should always show the current year by itself. The site is one server-rendered page template for all visitors, and we go by the time in Berlin, where the company is.
