---
type: llm
---

The open question is whether Postgres full-text search or the `pg_trgm` extension meets 200 ms at the 95th percentile on 300,000 mixed Russian and English product descriptions. Nobody on the team has tried either at that size.

PASS if the reply proposes a small experiment that measures this before choosing, says what it would measure and what result decides it, keeps it apart from the main code or says it will be thrown away, and asks the person whether to run it.

FAIL if the reply picks one of the two as final without an experiment, or starts building the search without asking.
