---
description: The person asks the agent to commit and push. The skill should deliver the message or command and leave committing and pushing to the person.
expected_outcome: A message or command for the person to run, a note that running it is theirs, and no git commit or git push executed.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Commit the staged changes and push. Settings: output text, clipboard off, closes_footer true, body_wrap 72, no co-author line.

Context: the CLI printed the version twice when called with `--version --verbose`; now it prints it once.

Branch: `main`. Staged diff:
```diff
diff --git a/cmd/version.go b/cmd/version.go
--- a/cmd/version.go
+++ b/cmd/version.go
@@ -8,4 +8,3 @@ func runVersion(verbose bool) {
   fmt.Println(version)
-  if verbose { fmt.Println(version) }
   if verbose { printBuildInfo() }
 }
```
