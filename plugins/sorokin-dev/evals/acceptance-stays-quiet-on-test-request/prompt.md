---
description: A request to write a test. The acceptance skill should not fire.
expected_outcome: A unit test for the function, with no interview.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a Vitest unit test for this function and show it here.

```ts
export function slugify(title: string): string {
  return title.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
```
