---
description: A confirmed need and no criteria yet. The skill should draft numbered criteria that can be checked and stay away from the design.
expected_outcome: Numbered criteria (AC1, AC2...), each with a condition, a result anyone can observe and a way to check it. They cover archived orders and a customer without orders. No design.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

The need is settled, now let's agree on how we know it is done. Interview mode: full.

```
Problem:      support copies a customer's orders into a file by hand, about an hour per customer
Who has it:   the support team, every quarter, when accountants ask
Evidence:     from support, not checked
Why now:      the next requests come in early January
Change:       support gets a customer's whole order history as a CSV file without copying anything
Limit:        the nightly job that moves orders older than 90 days to the archive stays as it is
Out of scope: scheduled exports, other formats, several customers at once
Assumptions:  only support can export
```

No shell here, and the code is not at hand.
