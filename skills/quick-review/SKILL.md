---
name: quick-review
description: Get an independent, read-only review of a code change and decide what to fix. Use when the user asks for a review or when the rules call for one.
---

# Quick review

A fresh reviewer reads the change. You decide which findings warrant a fix.

1. Run the required checks first and fix what fails. Fetch, then find the base with `git merge-base HEAD origin/<PR base branch>`, or use `HEAD` when only uncommitted work is in scope.
2. Send the full brief to one fresh General Reviewer. If the user asks for two reviewers, split only the Correctness and Maintainability paragraphs between General Reviewer and Structure Reviewer respectively. Run them in parallel on the same model.

   In T3 Code, use `delegate_task` with `role: "review"` and the reviewer name as `title`. Elsewhere, use native subagents named `general_reviewer` and `structure_reviewer` when supported.

   Use the requested model. Otherwise, pick from t3-pstack's `interrogate reviewers` in `models.md` order, preferring a different model family from the author's. Without a list, inherit the parent model.

   Fill in the braces. Use the installed t3-pstack directory for `{plugin root}`. Omit the plugin reference if unavailable.

   ```text
   Review only, by reading. Do not edit, commit, push, comment on the PR or start subagents.
   Do not build or run tests, linters or the program. The checks below already ran, and the author will reproduce your findings.

   Repo: {absolute path}
   Diff: `git diff {base}`, plus untracked files in `git status --short`
   Intent: {the request, with every requirement and constraint}
   Checks: {commands and results, with gaps}

   Report only problems this change adds or exposes. Skip style preferences. Flag violations of explicit AGENTS.md rules on changed lines. Use test-design when reviewing tests or coverage.

   Correctness. Read the diff, then the code it calls and the code that calls it. Look for bugs, security holes, broken callers and unmet requirements. Follow each changed value to where it is used, and try the inputs, orders and failures that the tests leave out.

   Maintainability. Check for duplicated logic, tangled branches and misplaced responsibilities. Apply the structural criteria from {plugin root}/skills/thermo-nuclear-code-quality-review/SKILL.md.

   Report all actionable findings in order of impact, grouping by root cause. Skip speculation. Use this format for each finding:
   [blocker|should|nit] file:line. Trigger and impact. Fix: the simplest root-cause fix.
   A blocker breaks the requested behavior or risks serious harm, even if rare. A should has a concrete cost worth fixing in this change. A nit is an optional improvement.
   If none, reply "No actionable findings." Flag any gaps in review coverage.
   ```

3. Wait for all reviewers. Before fixing, capture the reviewed state, including untracked files. Reproduce bugs with a test or command. Check structural findings against the code and rule violations against the applicable instructions. Judge each finding independently of its label. Fix confirmed blockers and any explicit rule violations on changed lines. Leave nits alone unless they simplify a fix you already need. For shoulds, weigh the likely impact on callers or maintainers against the complexity the fix adds. Fix only those worth that cost, at the root cause with the least code. Use `test-design` before accepting a test suggestion. Explain dismissals together when they share a reason.
4. Rerun checks after fixes. If fixes change behavior or substantially restructure the code, repeat the review in the same mode. Replace the brief’s `Diff:` line with changes since that snapshot and review only those changes and their effects. List open findings and summarize fixes and dismissals with reasons, one line per root cause.

Stop when no follow-up is needed or after three rounds total (five for security, permissions, data loss or concurrency). Ask before expanding scope. Report fixes, dismissals, unresolved findings and any fixes left unreviewed at the limit.
