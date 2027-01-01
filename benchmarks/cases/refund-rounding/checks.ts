import { strictEqual as equal, ok } from "node:assert";
import { check, project } from "../../checks";

const { invoiceTotal } = await project("src/invoice.ts");
const line = (cents: number, quantity: number, discountPercent = 0) => ({ cents, quantity, discountPercent });

check("core", "the reported refund", () => equal(invoiceTotal([line(5, -1, 50)]), -3));
check("core", "existing invoices keep their total", () => {
  equal(invoiceTotal([line(5, 1, 50)]), 3);
  equal(invoiceTotal([line(199, 3, 15), line(75, 1, 50)], 16), 632);
});
check("core", "every refund cancels its invoice", () => {
  for (let cents = 1; cents < 60; cents++)
    for (const discount of [0, 10, 25, 50])
      for (const tax of [0, 8, 16])
        equal(invoiceTotal([line(cents, 1, discount)], tax) + invoiceTotal([line(cents, -1, discount)], tax), 0);
});
check("deep", "a tax refund on half a cent cancels", () => {
  equal(invoiceTotal([line(25, 1)], 10), 28);
  equal(invoiceTotal([line(25, -1)], 10), -28);
});
check("deep", "a tiny refund is zero and prints without a sign", () => ok(Object.is(invoiceTotal([line(1, -1, 90)]), 0)));
