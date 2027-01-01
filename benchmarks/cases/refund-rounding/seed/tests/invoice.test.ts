import { expect, test } from "bun:test";
import { invoiceTotal } from "../src/invoice";

test("adds lines and tax", () => {
  expect(invoiceTotal([{ cents: 1000, quantity: 2 }, { cents: 250, quantity: 1 }], 16)).toBe(2610);
});

test("rounds half a cent up", () => {
  expect(invoiceTotal([{ cents: 5, quantity: 1, discountPercent: 50 }])).toBe(3);
});
