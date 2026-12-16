---
name: clarify
description: Interview that settles what is needed, why, and what is out of scope, before planning or building. Use when the person asks to clarify a task or to work out what they need, or asks for something sizeable without saying what problem it solves.
---

# Clarify

Settle the **need**: the problem, who has it, and what is different once it is solved. It works the same for software and for anything else, so use the person's own words.

You produce questions, then a summary the person confirms. Stay on the need: how to solve it and how to test it are later steps with their own questions. When a solution comes to mind, ask about the need behind it.

Before the first question, read [references/interview.md](references/interview.md): the rules for rounds, modes and finishing.

## 1. Size the request

When the request holds several parts that could be done and checked separately ("build a CRM"), say so and offer an **epic**: name the parts, one line each. Then ask only about what the parts share: the main problem, the overall scope, which part comes first. Details of one part wait for that part's own interview, right before work on it starts.

Once the person agrees to the list, put the epic and its parts where the project keeps its tasks, or in a file when it has no tracker.

## 2. Settle the need

| Item | Settled when you can say |
|---|---|
| Problem | what is wrong now, and who has it |
| Evidence | what shows that this is the real problem |
| Why now | what makes it worth doing at this moment |
| Change | what is different afterwards, so that anyone can see whether it happened |
| Limit | the main constraint |
| Out of scope | what will not be done |

Go through the items before writing any question. An item the request states is settled in the person's words, even when you could make it sharper. When all six are settled, your reply is the summary, with no questions before it.

A round holds at most one question per open item, so six at the very most. Evidence and change depend on the problem: while the problem is unknown, they wait for the next round. Dig deeper there too, where the answers show it is needed. A question that settles no item belongs to a later step, so leave it there: exact thresholds and edge cases to testing; technical limits, data fields, logistics and ways to fix or roll back to design.

**Evidence.** The stated problem, or the solution asked for, may miss the real cause. Look for proof in what you can reach. When nothing supports the problem, ask "how do we know?".

When the proof points elsewhere, say what you found and what it rests on, then ask one question: which problem to go after. Everything else depends on the answer, so that question is the whole round. The person decides: once they confirm the original request, work with it and leave the matter closed.

Done when every item is settled, or listed as an assumption in `blocking` mode.

## 3. Summarize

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

Write it in the person's language. **Evidence** says whether you checked the problem or took it on the person's word. **Out of scope** is always filled in; when the person named nothing, suggest what to leave out.

Done when the person says yes to the summary.
