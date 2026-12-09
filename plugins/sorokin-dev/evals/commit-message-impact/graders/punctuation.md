---
type: llm
---

PASS if every paragraph of the commit body and every bullet item in it ends without a closing period, comma, colon, semicolon, exclamation or question mark. Periods between sentences inside a paragraph are fine. A closing bracket, quote or backtick that pairs an earlier one is fine as the last character. Not judged: footer lines such as `Closes #482`, and a block label line such as `Impact:`, whose colon is part of the format.

FAIL if any body paragraph or bullet item ends with a period, comma, colon, semicolon, exclamation or question mark.
