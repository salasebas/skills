import { filterEntries, localDay, type Entry, type Filter } from "./entries";

const compare = (a: string, b: string) => (a < b ? -1 : a > b ? 1 : 0);
const hours = (minutes: number) => (minutes / 60).toFixed(2);
const field = (value: string) => (/[",\r\n]/.test(value) ? `"${value.replaceAll('"', '""')}"` : value);
const record = (values: string[]) => `${values.map(field).join(",")}\r\n`;

export function exportCsv(entries: readonly Entry[], filter: Filter = {}): string {
  const rows = filterEntries(entries, filter)
    .map((entry) => ({ entry, day: localDay(entry) }))
    .sort((a, b) => compare(a.day, b.day) || compare(a.entry.person, b.entry.person));
  const totals = new Map<string, number>();
  for (const { entry } of rows) totals.set(entry.person, (totals.get(entry.person) ?? 0) + entry.minutes);
  return [
    record(["date", "person", "project", "hours", "note"]),
    ...rows.map(({ entry, day }) => record([day, entry.person, entry.project, hours(entry.minutes), entry.note])),
    ...[...totals].sort(([a], [b]) => compare(a, b)).map(([person, minutes]) => record(["total", person, "", hours(minutes), ""])),
  ].join("");
}
