---
name: quick-review
description: Get an independent, read-only review of a code change and fix what it confirms. Use when the user asks for a review or when the rules call for one.
---

# Quick review

A fresh reviewer reads the change. You verify its findings and fix them.

1. Run the required checks first and fix what fails. Fetch, then find the base with `git merge-base HEAD origin/<PR base branch>`, or use `HEAD` when only uncommitted work is in scope. Get the size with `git diff --shortstat {base}`, counting untracked files and leaving out tests and generated files.
2. Send the brief to one fresh reviewer. In T3, use `delegate_task` with `role: "review"` and the first `interrogate reviewers` entry in `~/.config/t3-pstack/models.md`, or no `target` if it is missing. Elsewhere, use a native subagent. Fill in the braces.

   ```text
   Review only, by reading. Do not edit, commit, push, comment on the PR or start subagents.
   Do not build or run tests, linters or the program. The checks below already ran, and the author will reproduce your findings.

   Repo: {absolute path}
   Diff: `git diff {base}`, plus untracked files in `git status --short`
   Intent: {the request, with every requirement and constraint}
   Checks: {commands and results, with gaps}

   Read the full diff, then the code it calls and the code that calls it. Report only problems that this change adds or exposes. Look for bugs, security holes, broken callers and unmet requirements. Follow each changed value to where it is used, and try the inputs, orders and failures that the tests leave out. Skip style.

   Reply with `VERDICT: APPROVE` or `VERDICT: CHANGES`, then one line per finding:
   [blocker|should|nit] file:line. What goes wrong, with the input that triggers it. Fix: the root cause, with the least code.
   A blocker breaks the intent. A should is a real problem that callers will hit. Everything else is a nit.
   ```

3. Above 250 changed lines, start a second reviewer in parallel on the same model. Send the brief with its `Read the full diff` paragraph replaced by this one. `{plugin root}` is the folder that holds the t3-pstack plugin's `skills/`. Without the plugin, skip this step.

   ```text
   Read {plugin root}/skills/thermo-nuclear-code-quality-review/SKILL.md and apply it to this change. Another reviewer covers bugs. Report only structural problems in the changed code that are worth fixing now.
   ```

4. Wait for all reviewers. Reproduce each bug with a test or a command, and confirm each structural problem in the code. Fix the confirmed `blocker` and `should` findings together at their root cause, with the least code. Drop the rest and say why in one line.
5. If a fix changed behavior, run the checks and start another round with the brief. Replace its `Read the full diff` paragraph with the open findings, what you fixed or dropped and why, and the diff since the last round. Ask for a check of only those and the code they affect. Allow three rounds, or five for security, permissions, data loss or concurrency. Stop on approval or when only nits remain.

Stop and ask the user if the fixes go beyond the request. Report the findings you fixed, the ones you dropped and anything unapproved.
