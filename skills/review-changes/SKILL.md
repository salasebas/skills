---
name: review-changes
description: Review a diff, commit, branch, or PR for regressions, rule violations, and ineffective tests. Use tests for a suite audit or loop for review and fixes.
---

# Review changes

A single pass reports findings without editing. Only `loop` applies fixes.
Post a review only at the user's request, following [Post to GitHub](references/post-to-github.md).

## Scope

Use the requested paths and revision. Otherwise review local changes,
including untracked files, or the last commit if the tree is clean.

- Use `git status --short` and `git diff HEAD` for local work,
  `git diff --cached` for staged work, and `git show <sha>` for a commit.
- For a branch, compare from its merge base with the target branch.
  In a loop, include local edits and untracked files in subsequent reviews.
- For a PR, read the description and diff with `gh pr view` and `gh pr diff`.
  Record the head SHA. Read surrounding files at that revision.

Confirm the diff is nonempty. Capture the intent, exclusions, applicable
rules, and existing check results. Keep unrelated edits out of scope.

## Reviewer

Review in this session unless you wrote the change, the user requests a
reviewer, or this is a [loop](references/loop.md). In those cases start
one fresh, read-only reviewer per round. A reviewer never delegates.
Use T3 Code's `delegate_task` with role `review`, or native subagents outside
T3. In Codex use `fork_turns: "none"`.

Honor the requested model and effort. Otherwise choose the most capable
available alternative at `high`, preferring a different family among peers.
If no alternative model exists, disclose that and review in session for a single
pass. A loop needs a fresh reviewer, even on the same model. Report a missing requested
model, failed run, or missing reply as a blocker.

Use the [review brief](references/reviewer.md) for either route. Give the
reviewer its exact text, the repository, scope, intent, exclusions, and
check results, including gaps. Supply the diff if its checkout differs.
For UI changes, include the applicable design review guidance.
When several models are explicitly requested for a single pass, send each
the same brief independently and validate their combined findings.

## Validate and report

Check each finding and severity against the revision and its contract.
If the project names a reference version, check it before calling a
difference a bug. Report intentional upstream behavior separately.
The parent may run focused checks in isolation when authorized. Keep the reviewed tree
unchanged. Consult existing PR feedback after the independent pass.
Validate those claims too and credit the source.

Group confirmed findings by cause, highest impact first. Give each a stable
ID, severity, location, trigger, consequence, evidence, and root-cause fix.
Drop refuted claims. Put unresolved checks under `Not checked`.
Summarize what changed and state whether to ship or which IDs need fixes.
A review with no findings is valid.

## Tests audit

For `tests` or an explicit suite audit, review in this session without a
diff. Use [Tests reviewer](references/tests.md) on the requested scope or
all suites by default. Include the production paths needed to check the
assertions. Report coverage of the audit and exclusions. Stay read-only.

## Loop

When the user or calling skill requests a loop, follow [Loop](references/loop.md).
