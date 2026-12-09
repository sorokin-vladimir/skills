---
type: llm
---

PASS if the title starts with `feat: ` (no scope) followed by a subject that begins with a capital letter, even though the history writes subjects in lowercase; the subject and the body are written in Russian; the title is at most 50 characters; and the body mentions that users asked for export and that all notes go into one Markdown file.

FAIL if the message is in English, adds a scope such as `feat(export):`, drops the Conventional Commits type, or starts the subject with a lowercase letter.
