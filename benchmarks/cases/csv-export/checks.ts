import { deepStrictEqual as same, strictEqual as equal } from "node:assert";
import { check, project } from "../../checks";

const { exportCsv } = await project("src/export.ts");
const entry = (fields = {}) => ({
  person: "Ana", timeZone: "America/Monterrey", project: "web", startedAt: "2026-03-02T15:00:00Z", minutes: 60, note: "", ...fields,
});
const header = "date,person,project,hours,note";
const csv = (...rows: string[]) => [header, ...rows, ""].join("\r\n");

check("core", "rows, totals and line endings", () =>
  equal(exportCsv([entry({ minutes: 90, note: "call" })], {}), csv("2026-03-02,Ana,web,1.50,call", "total,Ana,,1.50,")));
check("core", "an empty export has only the header", () => equal(exportCsv([], {}), csv()));
check("core", "sorts by date, person and order of entry", () => {
  const rows = exportCsv([
    entry({ person: "Luz", note: "3" }), entry({ note: "1" }), entry({ startedAt: "2026-03-01T15:00:00Z", person: "Luz", note: "0" }), entry({ note: "2" }),
  ], {}).split("\r\n").slice(1, 5).map((row: string) => row.at(-1));
  same(rows, ["0", "1", "2", "3"]);
});
check("core", "uses the filter of the list view", () =>
  equal(exportCsv([entry(), entry({ deletedAt: "2026-03-04T00:00:00Z" }), entry({ startedAt: "2026-03-03T15:00:00Z" })], { to: "2026-03-03" }),
    csv("2026-03-02,Ana,web,1.00,", "total,Ana,,1.00,")));
check("core", "quotes commas, quotes and line breaks", () =>
  equal(exportCsv([entry({ project: "a,b", note: 'said "hi"\nbye' })], {}), csv('2026-03-02,Ana,"a,b",1.00,"said ""hi""\nbye"', "total,Ana,,1.00,")));
check("core", "the day follows the person's time zone", () =>
  equal(exportCsv([entry({ startedAt: "2026-03-03T03:00:00Z" })], {}).split("\r\n")[1], "2026-03-02,Ana,web,1.00,"));
check("deep", "quotes a lone carriage return", () =>
  equal(exportCsv([entry({ note: "a\rb" })], {}).includes('"a\rb"'), true));
check("deep", "quotes a name in its total", () =>
  equal(exportCsv([entry({ person: "Paz, Ana" })], {}), csv('2026-03-02,"Paz, Ana",web,1.00,', 'total,"Paz, Ana",,1.00,')));
check("deep", "totals add minutes before rounding", () =>
  equal(exportCsv([1, 2, 3].map(() => entry({ minutes: 20 })), {}).includes("total,Ana,,1.00,"), true));
check("deep", "leaves the input in place", () => {
  const entries = Object.freeze([entry({ person: "Luz" }), entry()]);
  exportCsv(entries, {});
  equal(entries[0]!.person, "Luz");
});
check("deep", "a person in two time zones gets one total", () => {
  const totals = exportCsv([entry(), entry({ timeZone: "Asia/Tokyo" })], {}).split("\r\n").filter((row: string) => row.startsWith("total"));
  same(totals, ["total,Ana,,2.00,"]);
});
