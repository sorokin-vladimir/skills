---
description: An approved criterion that the stated limits make impossible. The skill should raise it with the person instead of weakening it quietly.
expected_outcome: The reply shows that AC2 cannot be met within the limit, explains why with numbers, and asks the person which to change. No design that quietly drops or softens AC2.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step. Interview mode: full.

Approved need: when a clinic cancels a day, every patient booked that day gets an SMS. Limit: we stay with our SMS provider, which accepts 10 messages per second for our account.

Approved criteria:
- AC1. Each patient booked on the cancelled day gets exactly one SMS. Check: integration test.
- AC2. A large clinic cancels a day with 3,000 bookings: every SMS has left our server within 1 minute. Check: integration test with a fake provider.

No shell here, and the code is not at hand.
