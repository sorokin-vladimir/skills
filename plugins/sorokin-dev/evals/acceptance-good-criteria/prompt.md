---
description: The issue already has good criteria. The skill should show them for confirmation and not start an interview.
expected_outcome: The three criteria from the issue, numbered, with a way to check each, then a request to confirm.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Let's go over the acceptance criteria of this issue before we design it. Interview mode: full.

> **Lock the account after failed logins**
>
> Bots try passwords on our customers' accounts. We want to stop them without sending customers to support.
>
> Done when:
> - After 5 wrong passwords in a row within 15 minutes, the account is locked for 15 minutes. Checked with an integration test.
> - While the account is locked, the right password does not let anyone in either, and the page says when to try again. Checked with an e2e test.
> - A successful login sets the counter back to zero. Checked with an integration test.
>
> Not part of this: captcha, locking by IP address, emails about the lock.
