# Updating prflow

Compare both tstack files at the commit in the root SOURCES.md with their versions on main.

- [full-stop](https://github.com/t3dotgg/tstack/blob/main/skills/full-stop/SKILL.md) owns the open PR gate, WIP handling and handoff.
- [full-send](https://github.com/t3dotgg/tstack/blob/main/skills/full-send/SKILL.md) owns merge permissions, the merge gate and confirmation.

Apply changes common to both once in Steps. Keep differences under their respective command. Never carry merge permission into stop. Keep the explicit mode selection, root-cause fix, review-changes loop, file-pr, material rebase checks and high-risk approval local. Advance the recorded commit only after checking both sources.

Check a bare invocation, a quoted command, stop with auto-merge enabled, send with failed checks and send with a migration. Only a direct send request with passing checks and any required approval permits a merge.

Keep `$prflow review` local across upstream updates. Verify that an existing PR and its queue settings stay untouched, even when the user requests a specific reviewer.
