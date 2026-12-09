---
type: llm
---

PASS if the body explains that deliveries were lost when the receiver answered 503 (for example during its deploys), says the worker now retries with backoff, mentions why retries live in the worker rather than the queue (ordering per endpoint), and ends with the footer `Closes #482`.

FAIL if the body only restates the diff without the reason, invents a reason not given in the prompt, or has no `Closes #482` footer.
