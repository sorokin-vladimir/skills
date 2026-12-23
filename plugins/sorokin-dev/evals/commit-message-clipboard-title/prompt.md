---
description: Text mode with the clipboard setting on. The skill should copy the title alone and still show the whole message.
expected_outcome: The full message in the reply, and one clipboard command whose text is the title without the body or footer.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Write a commit message for my staged changes. Settings: output text, clipboard on, closes_footer true, body_wrap 72, no co-author line. The git output is below, no need to run git.

Context: customers in Japan were charged a hundred times too much, because yen has no minor unit and we multiplied every amount by 100.

Branch: `fix/318-yen-amount`

`git log -3 --format=%s`:
```
feat(billing): #301 Add yen prices
fix(billing): #296 Round invoice totals once
docs: Describe refund flow
```

`git diff --staged`:
```diff
diff --git a/src/billing/amount.ts b/src/billing/amount.ts
--- a/src/billing/amount.ts
+++ b/src/billing/amount.ts
@@ -3,3 +3,3 @@ export function toMinorUnits(amount: number, currency: string) {
-  return Math.round(amount * 100);
+  return Math.round(amount * 10 ** minorUnitDigits(currency));
 }
```
