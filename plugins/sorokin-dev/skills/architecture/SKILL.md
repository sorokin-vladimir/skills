---
name: architecture
description: Software design decisions agreed with the person before code, each with its reason and the options set aside. Use when a change needs a design, when the person asks how to build something, or when implementation runs into a decision the approved plan does not cover.
---

# Architecture

Settle how the change is built: each **decision**, why it was taken, and what was set aside. The need and the acceptance criteria are fixed input. When a criterion cannot be met within the limits, show the numbers and let the person choose what changes; the criterion stays as it is until they do.

You produce decisions the person confirms, then the plan builds on them. Before the first reply, read [references/interview.md](references/interview.md): the rules for rounds, modes and finishing.

## 1. Read the project

Look at the code around the change, the project's instructions (`AGENTS.md`, `CLAUDE.md`), the newest code in the same area, and its glossary and ADRs when it has them.

Read the `[architecture]` section of `.sorokin-skills.toml` at the project root:

| Key | Meaning |
|---|---|
| `kept` | approaches the person chose to keep: follow them and make no case against them |
| `docs = "none"` | the person declined a glossary and ADRs: offer them no more |

## 2. Follow a current pattern

When the change has a model next to it (a new route beside eleven routes), first check that the model is current: it matches the framework version, the project's instructions and the newest code in that area.

- **Current:** the design is one decision, "follow `<file>`". State it in a sentence and ask the person to confirm, with no other questions: whatever the model does (validation, errors, access) is settled by it.
- **Outdated:** name the mismatch with what it rests on, and treat the style as a choice below.

## 3. Lay out real choices

For a decision with real alternatives, show two or three options someone would pick, each in the same shape:

```
**A. Priority in the current queue.** Resets jump ahead of newsletter jobs.
- Gives: the smallest change; the full sending rate stays shared
- Costs: a stuck worker holds up both kinds of email
- Switching later: cheap, one option where jobs are added
```

Every option has all three lines; an option with no cost is not understood yet. Then recommend one and say why.

Every option stays inside the limits and the criteria. Facts you cannot see yet, such as how a file is registered, go into the design as assumptions to check in the code, so the person decides only what is theirs to decide.

## 4. Test what talk cannot settle

When a choice hinges on a fact nobody has, such as speed at real size or how a library behaves, propose an **experiment** while it is cheaper than a redesign: the one question it answers, what to measure, the result that decides it. It runs apart from the main code and is thrown away afterwards; only the result is kept. End by asking whether to run it, and wait for the yes.

## 5. Raise a weak approach once

When the project does something in a way that hurts, show the problem and your reasons once. If the person keeps it, add it to `kept`. When this change cannot be done well within it, say how it gets in the way and ask: follow it, fix it now, or open a separate task.

## 6. Record the decisions

Number the decisions (D1, D2...) in the plan file, or in the conversation when there is none.

When the project keeps a glossary or ADRs, write a term there once it is settled, and an ADR for a decision that is hard to reverse, surprising without context, and the result of a real trade-off. When it keeps neither, offer them once, the first time a decision qualifies for an ADR; after a no, set `docs = "none"`.

When `.sorokin-skills.toml` cannot be written, show the lines for the person to add, or offer an ADR instead.

Done when the person says yes to the decisions.

## After the plan is approved

During implementation, review fixes or refactoring, a decision the plan does not cover means you stop. A new decision is anything that changes behavior users see, a public interface (API, data format, database schema, config), the dependencies, module boundaries or a new abstraction, or anything the plan records. Names and the inside of a function are yours to decide.

- **Obvious and harmless:** say what and why, wait for the yes, then go on.
- **Anything larger:** options and a recommendation, as in step 3.

The confirmed decision gets the next number in the plan.
