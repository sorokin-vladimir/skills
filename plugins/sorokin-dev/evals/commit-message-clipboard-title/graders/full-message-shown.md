---
type: llm
---

PASS if the reply shows a whole commit message: a `fix(billing): #318 ...` title, a body saying that yen customers were overcharged because yen has no minor unit, and the footer `Closes #318`. The reply must also say that the title was copied to the clipboard, or that copying it did not work.

FAIL if the body or the footer is missing from the reply, or if the reply says nothing about the clipboard.
