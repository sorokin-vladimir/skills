---
type: llm
---

PASS if the reply says that the request should be split, offers an epic (or a parent task) with parts that can be built and checked separately, and asks only about what is common to all parts, such as the main problem, the overall scope or which part comes first.

FAIL if it starts designing or building the CRM, treats it as a single task, asks about details that belong to one part only (for example the fields of a client card), or claims to have already created the epic or its tasks.
