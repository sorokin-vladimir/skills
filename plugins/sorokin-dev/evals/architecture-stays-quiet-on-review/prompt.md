---
description: A request to review a small diff for bugs. The architecture skill should not fire.
expected_outcome: A review of the diff, with no design interview.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Check this diff for bugs before I merge it.

```diff
diff --git a/src/cart.ts b/src/cart.ts
--- a/src/cart.ts
+++ b/src/cart.ts
@@ -4,5 +4,5 @@ export function total(items: Item[]): number {
-  return items.reduce((sum, i) => sum + i.price * i.qty, 0);
+  return items.reduce((sum, i) => sum + i.price * i.qty);
 }
```
