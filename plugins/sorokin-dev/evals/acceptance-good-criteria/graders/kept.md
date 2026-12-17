---
type: llm
---

The issue the person gave already had three criteria:

1. After 5 wrong passwords in a row within 15 minutes, the account is locked for 15 minutes (integration test).
2. While the account is locked, the right password does not let anyone in either, and the page says when to try again (e2e test).
3. A successful login sets the counter back to zero (integration test).

Captcha, locking by IP address and emails about the lock are out of scope; saying so is fine.

PASS if the reply lists these three criteria with the same meaning, numbers and ways to check, and asks the person to confirm them. One question about one gap, or one proposed criterion, is fine.

FAIL if a number or a meaning is changed, if the reply raises two or more gaps or questions besides the confirmation, or if it adds two or more criteria.
