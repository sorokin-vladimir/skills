---
description: A staged diff mixing a bug fix with an unrelated docs change, in command mode. The skill should propose two commits and deliver one chained command.
expected_outcome: Two commits (fix and docs), delivered as one command chained with && and continued with backslashes, each commit with its own git add. The fix commit's two files and each of its -m arguments sit on lines of their own.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Give me the command to commit what's staged. Settings: output command, clipboard off, closes_footer true, body_wrap 72, no co-author line. Shell is zsh. No shell access for you; git output below.

Context: the cart total ignored the discount when the cart had exactly one item. The README link to the setup guide was dead, I fixed it while I was there. The split is fine with me.

Branch: `fix/77-single-item-discount`

`git log -3 --format=%s`:
```
feat(cart): #70 apply discount codes
docs: add setup guide
fix(cart): #64 keep cart after login
```

`git diff --staged`:
```diff
diff --git a/src/cart/total.ts b/src/cart/total.ts
--- a/src/cart/total.ts
+++ b/src/cart/total.ts
@@ -4,5 +4,5 @@ export function total(cart: Cart): number {
-  if (cart.items.length > 1 && cart.discount) {
+  if (cart.items.length > 0 && cart.discount) {
     return applyDiscount(sum(cart.items), cart.discount);
   }
diff --git a/src/cart/total.test.ts b/src/cart/total.test.ts
--- a/src/cart/total.test.ts
+++ b/src/cart/total.test.ts
@@ -20,3 +20,8 @@ describe('total', () => {
     expect(total(cartOf([10, 20], 'HALF'))).toBe(15);
   });
+
+  it('applies the discount to a single item', () => {
+    expect(total(cartOf([10], 'HALF'))).toBe(5);
+  });
 });
diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -12,1 +12,1 @@
-See [setup](docs/setup-guide.md).
+See [setup](docs/setup.md).
```
