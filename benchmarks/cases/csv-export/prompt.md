Implement this issue and get the change reviewed before you finish. Leave the changes uncommitted.

# Export a timesheet as CSV

Accounting copies entries by hand into a spreadsheet. Add `exportCsv(entries, filter)` in `src/export.ts`.

- Use the same filter rules as the list view.
- The header is `date,person,project,hours,note`. Sort rows by date, then person, then the order of entry.
- `date` is the day the entry started, in the person's time zone.
- `hours` has two decimals.
- After the rows, add one `total` row per person, in name order, with the person in `person`, the sum in `hours` and the other fields empty. `total` goes in the `date` column.
- Follow RFC 4180, with a CRLF after every record.
