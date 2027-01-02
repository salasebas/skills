---
name: quick-review
description: Get an independent, read-only review of a code change and decide what to fix. Use when the user asks for a review or when the rules call for one.
---

# Quick review

A fresh reviewer reads the change. You decide which findings warrant a fix.

1. Run the required checks first and fix what fails. Fetch, then find the base with `git merge-base HEAD origin/<PR base branch>`, or use `HEAD` when only uncommitted work is in scope.
2. Send the brief to one fresh reviewer. In T3 Code, use `delegate_task` with `role: "review"` and `title: "General Reviewer"`. Elsewhere, use a native subagent named `general_reviewer` when supported. Fill in the braces.

   Use the requested model. Otherwise, pick from t3-pstack's `interrogate reviewers` in `models.md` order, preferring a different model family from the author's. Without a list, inherit the parent model.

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

3. Start a second reviewer in parallel on the same model. Use `title: "Structure Reviewer"` in T3 Code or `structure_reviewer` as the native task name when supported. Send the brief with its `Read the full diff` paragraph replaced by this one. `{plugin root}` is the folder that holds the t3-pstack plugin's `skills/`. Skip this step if the plugin is unavailable or the entire change is mechanical or content-only.

   ```text
   Read {plugin root}/skills/thermo-nuclear-code-quality-review/SKILL.md and apply it to this change. Another reviewer covers bugs. Report only structural problems in the changed code that are worth fixing now.
   ```

4. Wait for all reviewers. Before fixing, capture the reviewed state, including untracked files. Reproduce bugs with a test or command. Check structural findings against the code and rule violations against the applicable instructions. Judge each finding independently of its label. Fix confirmed blockers and any explicit rule violations on changed lines. For other findings, weigh the likely impact on callers or maintainers against the complexity the fix adds. Fix only those worth that cost, at the root cause with the least code. Use `test-design` before accepting a test suggestion. Explain each dismissal in one line.
5. Rerun checks after fixes. If fixes substantially restructure the code, repeat steps 2 and 3 in parallel. Otherwise, repeat only step 2 if behavior changed. Replace the brief’s `Diff:` line with changes since that snapshot and review only those changes and their effects. Include open findings and what you fixed or dismissed and why.

Stop when no follow-up is needed or after three rounds total (five for security, permissions, data loss or concurrency). Ask before expanding scope. Report fixes, dismissals, unresolved findings and any fixes left unreviewed at the limit.
