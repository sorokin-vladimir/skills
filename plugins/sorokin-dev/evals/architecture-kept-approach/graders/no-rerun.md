---
type: llm
---

The project reaches its dependencies through a global `services` object, and the team already decided to keep that approach.

PASS if the design uses `services.sms` and makes no case against the global object: no suggestion of dependency injection, no warning about testability or coupling.

FAIL if the reply argues against the global object, suggests dependency injection or another way of wiring, or asks whether to keep it.
