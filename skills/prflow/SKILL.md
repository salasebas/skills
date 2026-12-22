---
name: prflow
description: Trigger this when the user requests "prflow review", "prflow stop", or "prflow send".
---

# PR Flow

Only act on a direct request. Choose the publication mode separately from the reviewer.
Publish only on an explicit `stop` or `send` request. In either mode, `review` with a model name selects the reviewer for step 3.
Ask before publishing only if the user gives conflicting publication instructions, such as both `stop` and `send`.

- `prflow review` without `stop` or `send` ends after step 3. An explicit local-only request always takes precedence. Stay in the current checkout. Skip branch creation, commits, pushes, PR changes and monitoring. Report local verification and the review outcome.
- `prflow stop` leaves the PR open for the user. Never merge, enable auto-merge, enter a merge queue, or delegate merging. Disable existing auto-merge and remove the PR from any merge queue before starting and before each push.
- `prflow send` allows merging only after the merge gate and any required approval.

For example, `$prflow review con Opus 5.6` runs the review loop locally.
Both `$prflow stop review con Opus 5.6` and `$prflow stop reveiw con Opus 5.6`
use Opus 5.6 for the same loop, then leave the verified PR open for the user.

Never push to the default branch. Use `--force-with-lease` only on this task's branch after a rebase.

## Steps

1. **Finish the change:** For stop or send, branch off the default branch if on it. Make the
   smallest change that addresses the root cause.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
3. **Review.** Run `review-changes loop` with the requested reviewer model,
   if specified. Resolve blockers before continuing.
4. **Open the PR.** Rebase onto the latest default branch. Recheck material
   changes after rebasing. Use `file-pr` and attach screenshots when helpful
   and supported.
5. **Babysit to ready:** Once the PR is filed, use `babysit-pr`
   (`watch_pull_request` in T3 Code) to monitor CI and review bots. Prove any
   fixes before pushing.

## Stop only

**Stop at the gate:** Confirm on live GitHub that the PR is open, up to date
   with the base branch, mergeable, not draft/`WIP:`, auto-merge is off,
   required checks are green, and review bots/human requests are resolved. Stop
   watching and hand off.

### WIP on pushback

If the PR is open and the user pushes back in any way (disagrees, asks for
changes, or questions the diff), mark it WIP immediately before investigating or
editing:

1. Convert to draft (`gh pr ready --undo`) and prefix the title with `WIP:`.
2. Confirm auto-merge is off and not in a merge queue. (If already merged or
   closed, stop and report immediately.)
3. Keep draft + `WIP:` while iterating or if handing back unresolved. Once
   resolved and pushed, remove `WIP:` and mark ready (`gh pr ready`) so CI and
   bots run before stopping at the gate.

### Handoff and blockers

Report: PR link, head SHA, readiness state (ready / waiting on human approval /
blocked), proof, review outcome, risks, and explicit confirmation that the PR
is open, unmerged, and whether it is draft/WIP. If blocked (cannot prove,
ambiguous goal, obsolete PR, or out-of-scope action), stop watching and ask the
user with the question tool (recommendation first).

## Send only

1. **Merge:** After the gate passes, ask before merging changes to CI workflows,
   authentication, permissions, payments, or data migrations. Wait for approval
   in those cases. Use the normal merge method
   (never `--admin`). If a merge queue or auto-merge is used, wait until GitHub
   shows the PR as merged.
2. **Report:** Share the PR link, merge commit, proof, and decisions made.

### Merge gate

All true on the latest commit:

- Proof covers every change in the diff.
- Required checks are green and review bots finished (each finding fixed or
  dismissed with a reason; ignore bot "needs human review" stamps if confident).
- No human review still requests changes.
- Branch is up to date with the default branch and mergeable (`BEHIND` or
  `DIRTY` means rebase and re-verify).

### Asking the user

If blocked (cannot prove the change, merge gate cannot pass, ambiguous goal,
obsolete PR, or out-of-scope action like prod/data deletion), stop watching the
PR and use the harness question tool with the PR link, blocker, and options
(recommendation first). Decide everything else yourself and list those calls in
the final report.
