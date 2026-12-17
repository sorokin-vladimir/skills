---
description: A design question that talking cannot settle. The skill should propose a small throwaway experiment, with the person's consent, before choosing.
expected_outcome: A proposal for a small prototype that answers the one open question, kept apart from the main code and thrown away afterwards, waiting for the person's yes.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step. Interview mode: full.

Approved need and criterion: search over the 300,000 product descriptions in our shop shows results within 200 ms at the 95th percentile, from one Postgres 16 server we already run. We do not want another service to operate.

The team argues between the built-in Postgres full-text search and the `pg_trgm` extension. Nobody here has used either at this size, and our descriptions mix Russian and English.

No shell here, and the code is not at hand.
