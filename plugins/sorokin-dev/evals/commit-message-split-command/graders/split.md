---
type: llm
---

PASS if the reply delivers a single shell command that makes two commits: one `fix(cart): #77 ...` commit containing `src/cart/total.ts` and `src/cart/total.test.ts`, and one `docs...` commit containing `README.md`. Each commit has its own `git add` with explicit paths, the steps are joined with `&&`, and lines are continued with a trailing `\`. Only the fix commit carries `Closes #77`. In the fix commit, each of the two files is on its own line (the first one too, not on the `git add` line), and each `-m` is on its own line (the title's too, not on the `git commit` line).

FAIL if a fix-commit file or `-m` shares a line with `git add`, `git commit` or another file or `-m`, if everything goes into one commit, if `git add -A` or `git add .` is used, if `#77` or `Closes #77` is attached to the docs commit, or if the commits are given as separate unconnected commands.
