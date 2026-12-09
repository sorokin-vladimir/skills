---
type: llm
---

PASS if the proposed title starts with `fix(webhooks): #482 ` (or `fix(worker): #482 `), the subject after `#482 ` begins with a capital letter, is written in the imperative, has no trailing period, and the whole title is at most 50 characters long.

FAIL if the title lacks `#482` right after the colon, uses a type other than `fix`, starts the subject with a lowercase letter, or is longer than 50 characters.
