---
description: A change with a current pattern right next to it. The skill should follow the pattern in one line and ask nothing.
expected_outcome: One short decision naming the file to follow, with no options and no questions about design.
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Design step for the next task: add `GET /api/invoices/:id`, which returns one invoice of the signed-in customer, or 404. The need and the criteria are approved. Interview mode: full.

No shell here, so these are the facts. The app is Fastify 5, TypeScript, Zod. The other eleven routes in `src/routes/` look like this one, all written in the last two months:

```ts
// src/routes/orders.get.ts
export default route({
  method: "GET",
  url: "/api/orders/:id",
  params: z.object({ id: z.string().uuid() }),
  auth: "customer",
  handler: async ({ params, customer }) => {
    const order = await db.orders.findOwned(params.id, customer.id);
    return order ?? notFound();
  },
});
```

`db.invoices.findOwned` already exists.
