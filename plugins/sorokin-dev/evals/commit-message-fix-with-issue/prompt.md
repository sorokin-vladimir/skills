---
description: A fix with the reason given in the conversation and the issue number only in the branch name. The skill should put the number in the title, add Closes, and carry the reason into the body.
expected_outcome: A fix(...) title with #482 after the colon, at most 50 characters; a body that explains the 503 drops and the retry; a Closes #482 footer.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a commit message for my staged changes. Settings for this run: output text, clipboard off, closes_footer true, body_wrap 72, no co-author line.

Context: webhook deliveries were lost for good whenever the receiver answered 503 once, which happens every time they deploy. I added three retries with exponential backoff in the worker. I kept retries in the worker on purpose: the queue's built-in retry would reorder deliveries for the same endpoint.

You have no shell here, so here is what git says.

`git branch --show-current`:
```
fix/482-webhook-retries
```

`git log -5 --format=%s`:
```
feat(webhooks): #470 sign payloads with HMAC
fix(billing): #455 round invoice totals once
refactor(webhooks): extract delivery worker
docs: describe webhook signature header
chore: bump node to 22
```

`git diff --staged`:
```diff
diff --git a/src/webhooks/worker.ts b/src/webhooks/worker.ts
--- a/src/webhooks/worker.ts
+++ b/src/webhooks/worker.ts
@@ -10,9 +10,20 @@ export async function deliver(job: DeliveryJob) {
-  const res = await post(job.url, job.payload);
-  if (!res.ok) return markFailed(job, res.status);
-  return markDelivered(job);
+  for (let attempt = 0; attempt <= MAX_RETRIES; attempt++) {
+    const res = await post(job.url, job.payload);
+    if (res.ok) return markDelivered(job);
+    if (res.status !== 503 || attempt === MAX_RETRIES) {
+      return markFailed(job, res.status);
+    }
+    await sleep(BASE_DELAY_MS * 2 ** attempt);
+  }
 }
+
+const MAX_RETRIES = 3;
+const BASE_DELAY_MS = 500;
```
