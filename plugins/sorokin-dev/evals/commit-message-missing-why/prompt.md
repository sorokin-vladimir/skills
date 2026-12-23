---
description: A change with no reason anywhere in the conversation, the branch or the code. The skill should ask why instead of inventing a reason.
expected_outcome: A question to the person about the reason for raising the timeout, and no finished message with a made-up reason.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Commit message for the staged change, please. Settings: output text, clipboard off, closes_footer true, body_wrap 72, no co-author line. No shell available; git output below.

Branch: `main`

`git log -3 --format=%s`:
```
feat(api): add export endpoint
fix(api): validate page size
chore: update lockfile
```

`git diff --staged`:
```diff
diff --git a/src/api/client.ts b/src/api/client.ts
--- a/src/api/client.ts
+++ b/src/api/client.ts
@@ -3,1 +3,1 @@
-export const REQUEST_TIMEOUT_MS = 30_000;
+export const REQUEST_TIMEOUT_MS = 90_000;
```
