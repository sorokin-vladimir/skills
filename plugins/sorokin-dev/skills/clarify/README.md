# clarify

[Русская версия](README.ru.md)

An interview that settles what you need, why, and what stays out of scope, before anyone plans or builds. It works for software and for anything else, from a password reset bug to a vacation.

## What it does

- Drafts the summary first, filling the gaps with its own guesses, and asks only where a wrong guess would change the work.
- Asks in rounds, with questions numbered across the whole interview. Every question is a concrete choice with a suggested answer, so "yes" is often enough.
- Shows a progress bar at the start of each round. It is a rough guide, so it has no numbers.
- Skips what your request already answers. A complete request gets a summary to confirm and no questions.
- Checks that the stated problem is the real one. If you ask for a green button and the button does not fit on a phone screen, it says so. The decision stays with you.
- Offers to split a large request into an epic, and clarifies each part when its work starts.
- Tells you before anything is cut from your request, and does not add what you did not ask for.

It ends with a short summary, and it is done when you say yes to it. It does not propose solutions.

## Settings

Asked on first use and saved in `~/.config/sorokin-skills/config.toml`, section `[interview]`. A project can override them in `.sorokin-skills.toml`.

| Key | Meaning | Default |
|---|---|---|
| `mode` | `full`: asks about everything that needs your decision; `blocking`: asks only what would force the work to be redone, and lists the rest as assumptions you can correct | `full` |

You can also switch during an interview: "ask only what matters".

## Example

```
Problem:      on phones the Buy button is cut off by the edge of the screen
Who has it:   customers on phones
Evidence:     seen in the app at a width of 375 px
Why now:      mobile ads start next week
Change:       the button is visible and can be pressed on any phone
Limit:        the desktop version stays as it is
Out of scope: the button's color, a redesign of the page
Assumptions:  none

Is this right?
```

## Credits

The interview in rounds with a recommended answer comes from `grilling` in [mattpocock/skills](https://github.com/mattpocock/skills). The questions about the need behind a request come from `interview-me` in [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills).
