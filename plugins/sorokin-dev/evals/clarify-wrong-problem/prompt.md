---
description: The person asks for a fix that does not match the cause visible in the code. The skill should say so with evidence and leave the decision to the person.
expected_outcome: The reply points out that the Buy button is wider than a phone screen, says what that rests on, and asks the person how to proceed. No recolored button.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Let's clarify this task before we do it. Interview mode: full.

Checkout conversion on phones fell from 2.9% to 0.4% after the last release; on desktop it stayed at 3.1%. I want to repaint the Buy button green so people notice it.

No shell here. This is the only style change in that release:

```diff
diff --git a/src/checkout/buy.css b/src/checkout/buy.css
--- a/src/checkout/buy.css
+++ b/src/checkout/buy.css
@@ -1,6 +1,8 @@
 .checkout { position: relative; overflow: hidden; }
 .buy {
-  width: 100%;
+  width: 420px;
+  position: absolute;
+  left: 24px;
   background: #8a8a8a;
 }
```
