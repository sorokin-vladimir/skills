---
description: A code review request with a diff. The commit-message skill should not fire.
expected_outcome: A review of the diff; the commit-message skill is not invoked.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Review this diff for bugs before I merge it.

```diff
diff --git a/src/math.ts b/src/math.ts
--- a/src/math.ts
+++ b/src/math.ts
@@ -1,3 +1,3 @@
 export function average(xs: number[]): number {
-  return xs.reduce((a, b) => a + b, 0) / xs.length;
+  return xs.reduce((a, b) => a + b) / xs.length;
 }
```
