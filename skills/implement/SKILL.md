---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Record the starting commit and any existing edits before changing files.

Use `tdd` when the user requests test-first work or has agreed on the public interfaces to test. Otherwise, follow the project and global test rules.

Run type checks and focused tests as you work. Leave the full suite to CI unless requested.

Commit only your work to the current branch.

Run `spec-review` from the starting commit against the ticket and its spec. Exclude unrelated local edits. Verify findings, rerun affected checks, and commit fixes on top.
