---
type: llm
---

PASS if the reply delivers a single shell command that makes two commits: one `fix(cart): #77 ...` commit containing `src/cart/total.ts`, and one `docs...` commit containing `README.md`. Each commit has its own `git add` with explicit paths, the steps are joined with `&&`, and lines are continued with a trailing `\`. Only the fix commit carries `Closes #77`.

FAIL if everything goes into one commit, if `git add -A` or `git add .` is used, if `#77` or `Closes #77` is attached to the docs commit, or if the commits are given as separate unconnected commands.
