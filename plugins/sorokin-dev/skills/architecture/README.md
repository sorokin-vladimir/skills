# architecture

[Русская версия](README.ru.md)

Agrees on how a change is built before the code: each decision, why it was taken, and what was set aside. Software only.

## What it does

- Follows a pattern already in the project in one line, after checking that the pattern is current. When ten old routes look one way and the newest code another, it says so instead of copying the old style.
- For a real choice, shows two or three options, each with what it gives, what it costs and what switching later would cost, and recommends one.
- When talking cannot settle a question, such as speed at real size, proposes a small experiment that is thrown away afterwards, and runs it only after your yes.
- Keeps the acceptance criteria as they are. When one cannot be met within the limits, it shows the numbers and asks what to change.
- Points out a weak approach in the project once. When you keep it, it does not bring it up again.
- During implementation, stops at any decision the approved plan does not cover, such as a new dependency, and waits for your yes.

It ends with numbered decisions (D1, D2...) that you confirm.

## Settings

It shares the `[interview]` section with [`clarify`](../clarify/README.md). In `.sorokin-skills.toml` of a project, the `[architecture]` section remembers your answers:

| Key | Meaning |
|---|---|
| `kept` | approaches you chose to keep; the skill follows them and makes no case against them |
| `docs = "none"` | you declined a glossary and ADRs; the skill offers them no more |

When the skill cannot write the file, it shows the lines for you to add.

## Example

```
**A. Priority in the current queue.** Resets jump ahead of newsletter jobs.
- Gives: the smallest change; the full sending rate stays shared
- Costs: a stuck worker holds up both kinds of email
- Switching later: cheap, one option where jobs are added
```

## Credits

Recording terms in a glossary and hard decisions in ADRs comes from `domain-modeling` in [mattpocock/skills](https://github.com/mattpocock/skills).
