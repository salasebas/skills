---
name: finish
description: Clean up, verify, and review a local change without committing or publishing it.
disable-model-invocation: true
---

# Finish

Leave staging, commits, pushes, PRs, and merges to the caller.

## Scope

Check `git status --short`. Use the requested scope. Otherwise, compare
the working tree with the merge base of the current and target branches.
On the target branch, inspect local changes only. Include staged, unstaged,
and untracked files. Exclude unrelated work. Stop if the scope is empty.
Ask before editing if you cannot isolate the task.

## Clean up

If the change adds or edits comments, doc comments, or suppressions, follow
[no-comments](../no-comments/SKILL.md) on those changes. While its read-only
scout runs, inspect the rest of the diff for clutter. Wait for the report
before editing. Stop if the scout fails.

Verify findings and fix only issues this change introduced. Preserve
required comments, error handling, and public contracts.

## Verify

Run the relevant project checks. For a bug, reproduce the failure before
the fix and confirm the same case passes afterward. Use an isolated baseline
if the working tree already contains the fix. For UI or runtime changes,
exercise the affected flow. Remove temporary probes. Keep regression tests
that meet the project's test criteria.

## Review

Run [review-changes](../review-changes/SKILL.md) with `loop` on the same
scope. Pass the evidence and any requested reviewer model and effort.
Keep fixes local. After fixes, repeat the [comment audit](#clean-up) for
new or revised comments and suppressions before the next round or handoff.
Recheck affected behavior after any audit fixes.

Report the final changes, audit result or reason for skipping it, evidence,
review verdict, and remaining risks. Stop if a required audit or check
failed or if the final behavior lacks proof or reviewer approval.
