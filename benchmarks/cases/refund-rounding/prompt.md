Fix this issue. Leave the changes uncommitted.

# Refunds do not cancel their invoice

A refund repeats the lines of an invoice with negative quantities. The two totals must add up to zero. They are off by one cent when a line lands on half a cent.

```ts
invoiceTotal([{ cents: 5, quantity: 1, discountPercent: 50 }]) // 3
invoiceTotal([{ cents: 5, quantity: -1, discountPercent: 50 }]) // -2, expected -3
```

Totals of existing invoices must stay the same.
