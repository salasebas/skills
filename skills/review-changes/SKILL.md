---
name: review-changes
description: Review a diff, commit, branch, or PR for regressions, rule violations, and ineffective tests. Use tests for a suite audit or loop for review and fixes.
---

# Review changes

Review once, read-only. Only [Loop](references/loop.md) applies fixes.
Use it when the user or calling skill requests `loop`. For `tests` or a
suite audit, skip the diff and run the [tests audit](#tests-audit).

## Scope

Use the requested revision and paths. Default to local changes including
untracked files, or the last commit on a clean tree.

- Branch: diff from the merge base with the target.
- PR: read the description and diff with `gh pr view` and `gh pr diff`.
  Pin the head SHA for surrounding code and comments.

Confirm a nonempty diff. Exclude unrelated edits.

## Reviewer

Use the [brief](references/reviewer.md) in session. If you wrote the change,
the user requests a reviewer, or you're looping, send it verbatim to each
fresh reviewer. Include repository, scope, intent, exclusions,
check results and gaps, applicable UI guidance, and the diff if checkouts differ.

Default to one reviewer per round. For the first delegated review, you
may assign independent behaviors to parallel reviewers. Keep tightly
coupled changes together. Cover the whole scope and include shared
callers in each relevant assignment. The group counts as one round and
approves only if every reviewer approves.

Use T3 `delegate_task` with role `review`, otherwise native subagents
(Codex `fork_turns: "none"`). Honor requested models and effort. For a
multi-model pass requested by the user, give each model the whole scope
and the same brief independently. Validate the combined findings.

Default to the strongest alternative at high effort. Prefer another family
among equals. If no alternative exists, disclose it and use the current
session for a single pass or a fresh same-model reviewer for a loop.
Missing requested models, failed runs, and missing replies block approval.

## Validate and report

Verify each finding and severity against the reviewed revision and contract.
Check any pinned reference before calling a difference a bug. Separate
intentional upstream behavior. The parent may run authorized focused
checks in isolation without changing the reviewed tree.
After independent review, validate and credit existing PR feedback.

Group confirmed findings by cause, highest impact first. Apply the
brief's format and optional finding limit to the combined report.
Put gaps under `Not checked`. Summarize the
change and recommend shipping or list blocking IDs.
[Post to GitHub](references/post-to-github.md) only on request.

## Tests audit

Follow [Tests reviewer](references/tests.md) read-only in session.
Inspect the requested suites (default all) and relevant production paths.
Report coverage and exclusions.
