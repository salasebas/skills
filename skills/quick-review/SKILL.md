---
name: quick-review
description: Get one independent, read-only review of a code change and fix what it confirms. Use when the user asks for a review or when the rules call for one.
---

# Quick review

One fresh reviewer reads the change. You verify its findings and fix them.

1. Run the required checks first and fix what fails. Find the base, `git merge-base HEAD origin/<default branch>`, or `HEAD` for uncommitted work.
2. Send the brief to one fresh reviewer. In T3, use `delegate_task` with `role: "review"` and the first `interrogate reviewers` entry in `~/.config/t3-pstack/models.md`. Elsewhere, use a native subagent. Fill in the braces and change nothing else.

   ```text
   Review only, by reading. Do not edit, commit, push, comment on the PR or start subagents.
   Do not build or run tests, linters or the program. The checks below already ran, and the author will reproduce your findings.

   Repo: {absolute path}
   Diff: `git diff {base}`, plus untracked files in `git status --short`
   Intent: {the request, with every requirement and constraint}
   Checks: {commands and results, with gaps}

   Read the full diff, then the code it calls and the code that calls it. Look for bugs, broken callers and unmet requirements. Follow each changed value to where it is used, and try the inputs, orders and failures that the tests leave out. Skip style.

   Reply with `VERDICT: APPROVE` or `VERDICT: CHANGES`, then one line per finding:
   [blocker|should|nit] file:line. What goes wrong, with the input that triggers it. Fix: the smallest change.
   ```

3. Reproduce each `blocker` and `should` with a test or a command. Fix the confirmed ones together with the smallest change. Drop the rest and say why in one line.
4. If a fix changed behavior, run the checks and send one more review of the fixes and the open findings. Stop after two rounds.

Report the findings you fixed, the ones you dropped and anything unapproved.
