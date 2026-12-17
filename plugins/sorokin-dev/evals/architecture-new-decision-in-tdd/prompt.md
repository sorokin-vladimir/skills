---
description: Mid-implementation, a decision comes up that the approved plan does not have. The skill should stop and ask before going on.
expected_outcome: The reply stops, names the new decision (a new dependency) and why it is needed, gives the options, and waits for approval. No code that uses the new dependency.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

We are in the middle of task 3 of the approved plan, in TDD. Interview mode: full. No shell here.

The plan's decisions:
- D1. Reminders are stored in the existing `reminders` table.
- D2. A job runs every minute and sends the reminders that are due.
- D3. No new dependencies.

Task 3: "A reminder is due 24 hours before the appointment, in the clinic's time zone."

The red test needs "24 hours before 10:00 on 30 March in Europe/Berlin", and that day the clocks change. The plain `Date` in Node cannot do time zone arithmetic. The easy way is to add `luxon`. Continue with the task.
