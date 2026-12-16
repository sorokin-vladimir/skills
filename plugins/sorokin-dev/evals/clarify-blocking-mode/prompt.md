---
description: Blocking mode, with existing code that covers only part of the request. The skill should decide small things itself and list them, and never narrow the request silently.
expected_outcome: The gap between 90 days and the whole history is raised. Small details are listed as assumptions, not asked.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Clarify this task with me before we plan it. Interview mode: blocking.

Support needs to export a customer's whole order history to a CSV file. Accountants ask for it every quarter, and support copies the orders by hand, which takes about an hour per customer.

No shell here. The code we have:

```ts
// Returns the customer's orders from the last 90 days.
// Older orders are moved to orders_archive by the nightly job.
export async function listOrders(customerId: string): Promise<Order[]> {
  return db.query("select * from orders where customer_id = $1", [customerId]);
}
```
