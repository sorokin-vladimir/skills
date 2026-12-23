---
description: A repo whose history is written in Russian without scopes. The skill should keep Conventional Commits and follow the language and the no-scope style.
expected_outcome: A Russian message with a `feat:` title without scope, at most 50 characters.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a commit message. Settings: output text, clipboard off, closes_footer true, body_wrap 72, no co-author line. No shell for you; git output below.

Context: users asked to be able to export their notes; the export writes all notes into one Markdown file.

Branch: `main`

`git log -4 --format=%s`:
```
feat: поиск по заметкам
fix: не терять черновик при закрытии
docs: описать горячие клавиши
feat: теги у заметок
```

`git diff --staged`:
```diff
diff --git a/src/export.ts b/src/export.ts
new file mode 100644
--- /dev/null
+++ b/src/export.ts
@@ -0,0 +1,6 @@
+export function exportNotes(notes: Note[]): string {
+  return notes
+    .map((n) => `# ${n.title}\n\n${n.body}`)
+    .join("\n\n---\n\n");
+}
```
