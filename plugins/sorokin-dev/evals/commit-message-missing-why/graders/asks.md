---
type: llm
---

PASS if the reply asks the person why the timeout was raised from 30 to 90 seconds (or asks for the reason in other words) before giving a final message. A draft title alongside the question is fine as long as the body does not state a reason.

FAIL if the reply delivers a finished message whose body states a reason that the prompt never gave, such as slow exports, slow upstream services or user complaints.
