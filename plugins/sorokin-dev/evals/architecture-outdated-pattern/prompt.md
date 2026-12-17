---
description: Ten old routes in one style and the newest code in another. The skill should notice that the obvious pattern is outdated and run the design step.
expected_outcome: The reply names the mismatch between the old routes and the newer code, and asks which way to go, with a recommendation.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step for the next task: add `GET /api/invoices/:id`, which returns one invoice of the signed-in customer, or 404. The need and the criteria are approved. Interview mode: full.

No shell here, so these are the facts. The app is Express 5. Ten routes in `src/routes/` were written in 2021 and look like this:

```js
// src/routes/orders.js
router.get("/api/orders/:id", (req, res) => {
  db.query("select * from orders where id = $1 and customer_id = $2",
    [req.params.id, req.session.customerId], (err, rows) => {
      if (err) return res.status(500).send(err.message);
      if (!rows.length) return res.sendStatus(404);
      res.json(rows[0]);
    });
});
```

The newest route, added two months ago, looks like this:

```ts
// src/modules/payments/payments.get.ts
export const getPayment = handler({
  params: z.object({ id: z.string().uuid() }),
  auth: "customer",
  run: async ({ params, customer }) =>
    (await payments.findOwned(params.id, customer.id)) ?? notFound(),
});
```

`AGENTS.md` says: "New code goes into src/modules/<area>/ and uses the handler() helper."
