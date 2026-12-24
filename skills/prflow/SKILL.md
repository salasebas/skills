---
name: prflow
description: Use when the user requests "prflow stop" or "prflow send".
---

# PR Flow

Only act on a direct request. If the mode is unclear, ask before publishing.

- `prflow stop` leaves the PR open for the user. Never merge, enable auto-merge, enter a merge queue, or delegate merging. Disable existing auto-merge and remove the PR from any merge queue before starting and before each push.
- `prflow send` allows merging only after the readiness gate and send checks and any required approval.

Never push to the default branch. Use `--force-with-lease` only on this task's branch after a rebase.

## Steps

1. **Finish the change:** Branch first if on the default branch. Fix the root
   cause with the smallest change that satisfies the original request.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
   - For a performance number, vet the baseline, and each later number, with the
     **benchmark-checklist** skill. Read
     `~/.agents/skills/benchmark-checklist/SKILL.md` and follow it. Where `nproc`
     is unavailable, use the platform's equivalent core count.
   - For a change to a shared contract, find what else it could break with the
     **blast-radius** skill. Read `~/.agents/skills/blast-radius/SKILL.md` and
     follow it.
3. **Review.** Run `deslop` once on your changes only and recheck affected
   behavior. Then run `review-changes loop` with the requested reviewer model,
   if specified. Resolve blockers before continuing.
4. **Open the PR.** Rebase onto the latest default branch. Recheck material
   changes after rebasing. Use `file-pr` and attach screenshots when helpful
   and supported.
5. **Babysit to ready:** Once the PR is filed, use `babysit-pr`
   (`watch_pull_request` in T3 Code) to monitor CI and review bots. Prove any
   fixes before pushing.

## Readiness gate

In both modes, check the latest commit on GitHub. Require a current, mergeable
branch and passing required checks. Rebase and re-verify if behind or conflicted.
Resolve bot findings and human requests. No human review may still request changes.

If blocked by missing proof, an unclear goal, an obsolete PR, or work outside
scope, stop watching. Use the question tool with the PR link if available,
the blocker, and options. Recommend one first.

## Stop only

Confirm the PR is open, ready for review, free of `WIP:`, and has auto-merge
off. Stop watching and hand off.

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

### Handoff

Report the PR link, head SHA, proof, review outcome, risks, and status
(ready, waiting on human approval, or blocked).
Confirm the PR is open and unmerged. State whether it is draft or WIP.

## Send only

1. **Merge.** Require proof for the entire diff and wait for review bots.
   Fix each bot finding or explain its dismissal. Ignore automated requests
   for human review only when confident. If the gate cannot pass, follow the
   blocker instructions above. Decide other unblocked questions yourself.
   After all checks pass, ask and wait for approval before merging changes
   to CI workflows, authentication, permissions, payments, or data migrations.
   Use the normal merge method, never `--admin`. Wait until GitHub shows the
   PR as merged, including when using a queue or auto-merge.
2. **Report.** Share the PR link, merge commit, proof, and decisions.
