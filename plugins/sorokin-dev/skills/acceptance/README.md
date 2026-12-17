# acceptance

[Русская версия](README.ru.md)

Turns a settled need into acceptance criteria: checks that each pass or fail, so nobody argues later whether the work is done. It works for software and for anything else, from a CSV export to accepting a bathroom renovation.

## What it does

- Shows a draft of the criteria first. Each one names the situation, the result anyone can observe, and how to check it. You correct the draft instead of answering a long list of questions.
- Turns vague words into numbers and says where a number comes from: "fast" becomes "results within 1 second". What cannot be measured is marked as checked by a person, with the question that person answers.
- Keeps the list short: a criterion stays only if the goal is missed when it fails. Edge cases that will not happen in your task stay out.
- Takes criteria you already wrote as they are, and points out the one biggest gap, if there is one.
- When nobody has said what the thing is for, asks that first instead of inventing a goal.

It does not decide how the result is built, and it does not write the tests.

## Settings

It shares the `[interview]` section with [`clarify`](../clarify/README.md): `mode = "full"` or `"blocking"`.

## Example

```
AC1. The customer has orders older than 90 days: the file holds every one of them.
     Check: integration test
AC2. The customer has no orders: the file holds only the header row, and no error is shown.
     Check: integration test
AC3. The text of an error is clear to someone who does not know the code.
     Checked by a person: can they tell what happened and what to do next?
```
