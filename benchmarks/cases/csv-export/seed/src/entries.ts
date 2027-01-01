export type Entry = {
  person: string;
  timeZone: string;
  project: string;
  startedAt: string;
  minutes: number;
  note: string;
  deletedAt?: string;
};

/** `from` is inclusive and `to` is exclusive. Both are days in the person's time zone. */
export type Filter = { from?: string; to?: string; person?: string; project?: string };

export function localDay(entry: Entry): string {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: entry.timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(new Date(entry.startedAt));
}

export function filterEntries(entries: readonly Entry[], filter: Filter = {}): Entry[] {
  return entries.filter((entry) => {
    if (entry.deletedAt) return false;
    if (filter.person && entry.person !== filter.person) return false;
    if (filter.project && entry.project !== filter.project) return false;
    const day = localDay(entry);
    return (!filter.from || day >= filter.from) && (!filter.to || day < filter.to);
  });
}
