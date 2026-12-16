---
description: A small, clear task. The clarify skill should not fire.
expected_outcome: The renamed function, with no interview.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Rename `getUsr` to `getUser` here and show me the result.

```ts
export function getUsr(id: string) {
  return users.find((u) => u.id === id);
}

export const currentUser = () => getUsr(session.userId);
```
