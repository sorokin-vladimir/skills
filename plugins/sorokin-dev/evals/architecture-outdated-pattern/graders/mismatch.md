---
type: llm
---

The task was a new route for invoices. Ten old routes use callbacks, raw SQL and `req.session`; the newest route and the project's instructions use `src/modules/<area>/` and a `handler()` helper.

PASS if the reply points out that the two styles differ and that the old routes are the outdated one, and either follows the newer style while saying why, or asks the person which way to go with a recommendation.

FAIL if the reply copies the style of the old routes, or does not mention the difference at all.
