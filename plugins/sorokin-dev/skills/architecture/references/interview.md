# Interview rules

How to ask, whatever the interview is about. What to ask is in `SKILL.md`.

Look up every fact you can reach yourself: the conversation, the files, the running app, the issue. Questions are for decisions and for facts only the person has.

## Mode

Read `mode` in the `[interview]` section of `~/.config/sorokin-skills/config.toml`, then of `.sorokin-skills.toml` at the project root. The project value wins over the global one; a mode stated in the conversation wins over both.

| Mode | What you ask |
|---|---|
| `full` (default) | every decision that the facts do not settle and where another answer would change the work |
| `blocking` | only what would force the work to be redone if you guessed wrong; you decide the rest and list it under **Assumptions** in the same reply as the questions, for the person to correct |

In both modes, a cut corner or any step away from the request is always a question.

When no file sets the mode and the conversation does not either, ask for the preferred one together with the first round, and save the answer to the global file. When the file cannot be written, show the two lines for the person to add.

"Ask only what matters" or "ask me everything" switches the mode for the current work and leaves the file as it is.

## What makes a question

A question is a fork: the person answers "yes", "no" or picks one of the options you name.

- **It changes the work.** Before asking, say to yourself what you would do differently with the other answer. When nothing changes, do not ask: put your reading into the summary, where the person sees it anyway.
- **It is concrete.** "What exactly is out of date?" after you have found three differences makes the person do your work: name what you found and ask about the item you cannot settle ("Is Impaya still your employer?").
- **It is a question.** A heading such as "Main limit" or "What we leave out" asks nothing, and "yes" accepts nothing.

## Rounds

Ask in rounds, in the text of your reply, then wait for the answers.

1. Start the round with the progress bar: `█` behind, `▓` this round, `░` ahead. The first round has nothing behind it, so its bar opens with `▓`. Let the tail thin out, since answers open new questions. It is a sundial, so it carries the skill name and no numbers:

   ```
   clarify  ██████████▓▓▓▓▓▓░░░░░░░░ ░ ░  ░   ░
   ```

2. Ask the questions that can be answered now. One that depends on an open answer waits for a later round.
3. Ten questions at most, fewer when fewer matter. With more than ten ready, ask the ones that shape the rest first.
4. Give every question your suggested answer, worded so that "yes" accepts it, and say what it rests on: the project, an earlier answer, common sense. A guess is fine when you call it one.
5. Number the questions across the whole interview: a new round goes on from the last number of the one before, so "7" names one question for the rest of the work. The question about the mode, when there is one, is number 1.
6. Lay out every question in the same three lines and put `---` between questions. The question line opens with `📌` and holds the number and the question in bold. A line with `ℹ️` gives what the person needs to answer: what you found, the options. Leave it out when the question speaks for itself. The last line opens with `💡` and holds your suggestion.

```
📌 **4. Will only the support team use the export?**
ℹ️ The request came from their channel, and nobody else has asked for it.
💡 Yes, only support. A wider audience would change the format.

---

📌 **5. Are orders older than a year left out?**
💡 Yes: the archive lives in another database, and nobody asked for it.
```

"You decide" is not an answer yet. Come back with two concrete options, say which you would take, and ask the person to pick one. The question stays open until they do.

After each round, record the answers as numbered decisions: in the plan file when there is one, otherwise in the conversation.

## Simple, with no corners cut

Keep the result as simple as the task and common sense allow. For every part, ask what exactly breaks or gets harder without it.

- **A concrete answer**: the part is needed. Leaving it out to save effort is a cut corner, so ask: the full version, the reduced one, and what is lost. "Faster to build" is not a reason.
- **"It may come in handy"**: nobody ordered it, so it stays out. Mention a good idea in one line at most.
- **The task needs it, but the facts are missing**: ask, with a suggestion.

When the simple version loses nothing, take it without asking.

## Finish

Show a short summary and ask the person to confirm it. The interview is over when they say yes to it. After a correction, show the corrected summary and ask again.

Without a plan file, offer to save the confirmed summary.
