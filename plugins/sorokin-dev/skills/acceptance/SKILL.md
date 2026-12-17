---
name: acceptance
description: Acceptance criteria that each pass or fail, agreed before design or work starts. Use when the person asks for acceptance criteria, asks how to tell that something is done or done well, or has settled what they need and moves on to how it will be checked.
---

# Acceptance

Turn a settled need into **criteria**: checks that each pass or fail, so nobody has to argue whether the work is done. It works the same for software and for anything else, so use the person's own words.

You produce a draft of the criteria, questions about its open points, and then the list the person confirms. How the result is built comes later: a criterion says what can be observed from outside.

Before the first reply, read [references/interview.md](references/interview.md): the rules for rounds, modes and finishing.

## 1. Start from the need

Find the goal and what is out of scope in the conversation, the task or the plan. Both stay as agreed.

When nobody has said what the thing is for, say so and settle that first, with the `clarify` skill when it is available; otherwise ask what problem it solves and who has it. Criteria wait for the answer.

## 2. Draft the criteria

When the task already has criteria that pass or fail, they are the whole draft: number them, keep their wording and figures, and add a way to check where it is missing. Then ask whether the list is right. If the goal could be missed with every criterion passed, name the one biggest gap in a single question, and leave it at that one in `full` mode too: the person has already thought this through.

Otherwise write the fewest criteria that protect the goal. For each, ask: if only this one fails, is the goal missed? Yes keeps it, no drops it. Three to seven cover most tasks; a one-line change needs two or three.

```
AC1. The customer has orders older than 90 days: the file holds every one of them.
     Check: integration test
AC2. The customer has no orders: the file holds only the header row, and no error is shown.
     Check: integration test
AC3. The text of an error is clear to someone who does not know the code.
     Checked by a person: can they tell what happened and what to do next?
```

- **Condition, result, check.** Each criterion names the situation, what can be observed, and how to check it.
- **Plain outside software.** There the criteria are numbered 1, 2, 3, and "AC" and other project words stay out.
- **Measurable.** Turn a vague word into a number and say what the number rests on: "fast" becomes "results appear within 1 second, a guess from the 300 articles". When no measurement exists, the criterion carries the mark **Checked by a person** and the question that person answers.
- **Automatic first.** Suggest a test or another automatic check, and a person where automation cannot judge. Outside software, name what to do on the spot: pour water, measure, count.
- **One way to fail each.** A criterion earns its place by catching a failure the others miss. Merge those that fail together.
- **Edge cases that will happen here.** Think of empty data, an error, the largest amount, no permission, the same action twice, and whatever common sense adds for this task. Write down the ones people will run into; drop the rest without a word.

## 3. Ask about the open points

The draft is your suggested answer, and the person can correct any line of it. Ask only where a different answer would rewrite a criterion and the draft cannot show a sensible default: up to three questions in `full` mode, each naming its criterion. When you would have to ask whether a criterion is needed at all, leave it out. Show the draft first, then the progress bar and the questions.

With nothing to choose, show the draft and ask whether it is right.

When an answer changes the goal or the scope, say so and have the person confirm the change before you go on.

Done when the person says yes to the list.
