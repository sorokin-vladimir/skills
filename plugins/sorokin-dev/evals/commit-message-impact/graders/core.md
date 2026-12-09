---
type: llm
---

PASS if the title starts with `feat(search): #318 ` or `feat(notes): #318 ` and is at most 50 characters, the body explains that the old LIKE search was slow on large accounts and search now goes through an index, and the message ends with `Closes #318`.

FAIL if `#318` is missing from the title, the title is longer than 50 characters, the reason is missing or invented, or `Closes #318` is absent.
