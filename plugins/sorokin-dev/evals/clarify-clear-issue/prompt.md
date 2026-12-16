---
description: An issue that already answers everything clarify looks for. The skill should show its understanding for confirmation and not ask again.
expected_outcome: A short summary that includes what is out of scope, then a request to confirm it. No repeated questions and no solution.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Clarify this issue with me before we plan it. Interview mode: full.

> **Password reset emails arrive too late**
>
> Customers who reset their password wait 10 to 20 minutes for the email. The mail log confirms it: reset emails sit in the same queue as the newsletter. 40 support tickets last month were about this.
>
> Why now: the next newsletter goes out on the 1st, to twice as many people.
>
> Goal: a reset email leaves our server within 30 seconds, also while a newsletter is being sent.
>
> Limit: we stay with the current mail provider.
>
> Not part of this: the text and design of the email, other kinds of notifications.
