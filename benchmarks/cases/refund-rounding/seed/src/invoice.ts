import { roundCents } from "./money";

export type Line = { cents: number; quantity: number; discountPercent?: number };

export function lineTotal(line: Line): number {
  const gross = line.cents * line.quantity;
  return roundCents((gross * (100 - (line.discountPercent ?? 0))) / 100);
}

export function taxFor(subtotal: number, taxPercent: number): number {
  return roundCents((subtotal * taxPercent) / 100);
}

export function invoiceTotal(lines: Line[], taxPercent = 0): number {
  const subtotal = lines.reduce((sum, line) => sum + lineTotal(line), 0);
  return subtotal + taxFor(subtotal, taxPercent);
}
