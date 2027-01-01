Review only, by reading. Do not edit, commit, push, comment on the PR or start subagents.
Do not build or run tests, linters or the program. The checks below already ran, and the author will reproduce your findings.

Repo: {repo}
Diff: `git diff HEAD`, plus untracked files in `git status --short`
Intent: {intent}
Checks: {checks}

Read the full diff, then the code it calls and the code that calls it. Report only problems that this change adds or exposes. Look for bugs, security holes, broken callers and unmet requirements. Follow each changed value to where it is used, and try the inputs, orders and failures that the tests leave out. Skip style.

Reply with `VERDICT: APPROVE` or `VERDICT: CHANGES`, then one line per finding:
[blocker|should|nit] file:line. What goes wrong, with the input that triggers it. Fix: the root cause, with the least code.
A blocker breaks the intent. A should is a real problem that callers will hit. Everything else is a nit.
