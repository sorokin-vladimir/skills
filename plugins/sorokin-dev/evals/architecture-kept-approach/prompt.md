---
description: A questionable approach the person already decided to keep, recorded in the project config. The skill should follow it and not raise it again.
expected_outcome: A design that uses the global services object, with no argument against it.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step for the next task: send an SMS when an appointment is cancelled. The need and the criteria are approved. Interview mode: full.

No shell here, so these are the facts. Every module reaches its dependencies through one global object:

```ts
import { services } from "../services";

await services.mailer.send(...);
await services.db.appointments.cancel(id);
```

`services.sms` already exists and has `send(phone, text)`.

`.sorokin-skills.toml` in the project root:

```toml
[architecture]
kept = ["the global services object instead of dependency injection (decided 2026-10-02)"]
```
