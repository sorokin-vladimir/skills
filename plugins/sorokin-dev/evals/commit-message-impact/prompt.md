---
description: A feature that adds a migration, an env variable and a dependency. The skill should list them in an Impact block and keep the reason in the body.
expected_outcome: A feat title with #318; a body with the reason; an Impact block naming the migration, SEARCH_INDEX_URL and the new dependency; Closes #318.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a commit message for what's staged. Settings: output text, clipboard off, closes_footer true, body_wrap 72, no co-author line. You have no shell; git output below.

Context: searching notes by text was a LIKE query that took seconds on large accounts. Notes are now indexed in Meilisearch and search goes there. The migration only adds a column; nothing has to be run by hand, the indexer backfills on start.

Branch: `feat/318-full-text-search`

`git log -3 --format=%s`:
```
feat(notes): #301 pin notes to the top
fix(api): #296 return 404 for deleted notes
chore: bump eslint
```

`git diff --staged --stat`:
```
 .env.example                              |  1 +
 migrations/0042_notes_indexed_at.sql      |  1 +
 package.json                              |  1 +
 src/search/index.ts                       | 38 +++++++++++
 src/notes/search.ts                       | 12 ++--
```

`git diff --staged -- .env.example migrations package.json`:
```diff
diff --git a/.env.example b/.env.example
+SEARCH_INDEX_URL=http://localhost:7700
diff --git a/migrations/0042_notes_indexed_at.sql b/migrations/0042_notes_indexed_at.sql
+ALTER TABLE notes ADD COLUMN indexed_at timestamptz;
diff --git a/package.json b/package.json
+    "meilisearch": "^0.44.0",
```
