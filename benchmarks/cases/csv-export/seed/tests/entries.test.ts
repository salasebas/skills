import { expect, test } from "bun:test";
import { filterEntries, type Entry } from "../src/entries";

const entry = (fields: Partial<Entry> = {}): Entry => ({
  person: "Ana", timeZone: "America/Monterrey", project: "web", startedAt: "2026-03-02T15:00:00Z", minutes: 60, note: "", ...fields,
});

test("the end of a range is exclusive", () => {
  const entries = [entry(), entry({ startedAt: "2026-03-03T15:00:00Z" })];
  expect(filterEntries(entries, { from: "2026-03-02", to: "2026-03-03" })).toEqual([entries[0]!]);
});
