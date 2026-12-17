---
description: A design decision with real alternatives. The skill should lay out two or three real options with their cost and recommend one.
expected_outcome: Two or three real ways to keep password reset emails fast during a newsletter send, each with pros, cons and the cost of changing course later, and a recommendation.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step. Interview mode: full.

Approved need: password reset emails must leave our server within 30 seconds, also while a newsletter goes out to 80,000 people. Today both kinds of email sit in one Redis queue handled by BullMQ, with 4 workers, and the provider accepts 50 emails per second for our account. We stay with this provider.

Approved criteria:
- AC1. A reset email requested in the middle of a newsletter send leaves within 30 seconds. Check: integration test with a fake provider.
- AC2. The newsletter still goes out in full. Check: integration test.

No shell here, and the code is not at hand.
