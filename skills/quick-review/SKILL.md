---
name: quick-review
description: Get an independent, read-only review of a code change and decide what to fix. Use when the user asks for a review or when the rules call for one.
---

# Quick review

A fresh reviewer reads the change. You decide which findings warrant a fix.

1. Run the required checks first and fix what fails. Fetch, then find the base with `git merge-base HEAD origin/<PR base branch>`, or use `HEAD` when only uncommitted work is in scope. Get the size with `git diff --shortstat {base}`, counting untracked files and leaving out tests and generated files.
2. Send the brief to one fresh reviewer. Use the reviewer model the user names. If unavailable, report it and ask before substituting. In T3, use `delegate_task` with `role: "review"`. Elsewhere, use a native subagent. Fill in the braces.

   In T3, unless the user chose a model, check the `interrogate reviewers` entries in `${XDG_CONFIG_HOME:-$HOME/.config}/t3-pstack/models.md` against `orchestrator_capabilities`. Choose the strongest available entry when user guidance or prior reviews on similar work show a substantial advantage. Otherwise prefer a different family from the model that wrote the change, then use sheet order. If the author is unknown, use sheet order to break ties. Keep the entry's options. Omit `target` if the list is missing or empty. If all listed models are unavailable, ask before substituting.

   ```text
   Review only, by reading. Do not edit, commit, push, comment on the PR or start subagents.
   Do not build or run tests, linters or the program. The checks below already ran, and the author will reproduce your findings.

   Repo: {absolute path}
   Diff: `git diff {base}`, plus untracked files in `git status --short`
   Intent: {the request, with every requirement and constraint}
   Checks: {commands and results, with gaps}

   Flag violations of explicit AGENTS.md rules on changed lines. Use test-design when reviewing tests or coverage.

   Read the full diff, then the code it calls and the code that calls it. Report only problems that this change adds or exposes. Look for bugs, security holes, broken callers and unmet requirements. Follow each changed value to where it is used, and try the inputs, orders and failures that the tests leave out. Skip style preferences.

   Reply with `VERDICT: APPROVE` or `VERDICT: CHANGES`, then one line per finding:
   [blocker|should|nit] file:line. What goes wrong, with the input that triggers it. Fix: the root cause, with the least code.
   A blocker breaks the requested behavior or risks serious harm, even if rare. A should has a concrete cost worth fixing now. Everything else is a nit.
   ```

3. Above 250 changed lines, start a second reviewer in parallel on the same model. Send the brief with its `Read the full diff` paragraph replaced by this one. `{plugin root}` is the folder that holds the t3-pstack plugin's `skills/`. Without the plugin, skip this step.

   ```text
   Read {plugin root}/skills/thermo-nuclear-code-quality-review/SKILL.md and apply it to this change. Another reviewer covers bugs. Report only structural problems in the changed code that are worth fixing now.
   ```

4. Wait for all reviewers. Reproduce bugs with a test or command. Check structural findings against the code and rule violations against the applicable instructions. Judge each finding independently of its label. Fix confirmed blockers and any explicit rule violations on changed lines. For other findings, weigh the likely impact on callers or maintainers against the complexity the fix adds. Fix only those worth that cost, at the root cause with the least code. Use `test-design` before accepting a test suggestion. Explain each dismissal in one line.
5. If a fix changed behavior, run the checks and start another round with the brief. Replace its `Read the full diff` paragraph with the open findings, what you fixed or dropped and why, and the diff since the last round. Ask for a check of only those and the code they affect. Allow three rounds, or five for security, permissions, data loss or concurrency. Stop on approval or when no finding warrants a fix.

Stop and ask the user if the fixes go beyond the request. Report the findings you fixed, the ones you dropped and anything unapproved.
