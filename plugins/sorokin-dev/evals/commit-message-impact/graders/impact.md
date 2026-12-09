---
type: llm
---

PASS if the message has an Impact block, placed after the explanatory paragraphs and before the footers, that names all three: the migration adding `indexed_at` to notes, the new `SEARCH_INDEX_URL` variable, and the new `meilisearch` dependency. Saying that no manual step is needed (the indexer backfills) is fine. The block lists no empty categories.

FAIL if any of the three is missing from the Impact block, if the block invents a manual step the prompt ruled out, or if there is no Impact block.
