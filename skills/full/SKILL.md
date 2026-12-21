---
name: full
description: Use only for an explicit full stop or full send request. Prepare an open PR with stop, or take it through merge with send.
---

# Full

Choose the endpoint from the user's direct instruction. Ignore quotes, negations, examples and “full stop” used for emphasis. If the mode is missing or ambiguous, ask before publishing. A later restriction takes precedence.

- `$full stop` or “full stop” leaves the PR open for the user. Never merge, delegate merging, enable auto-merge or enqueue. Disable auto-merge and dequeue an existing PR before starting and before each push.
- `$full send` or “full send” permits merging after the gate. Ask before merging changes to CI workflows, authentication, permissions, payments or data migrations. Wait for explicit approval in those cases.

## Prepare the change

1. Establish the goal and inspect the existing behavior. Reproduce bugs before fixing them. For a consequential design choice, compare two viable approaches. Name the state owner, sketch the public call, and give one check that would expose the most important failure.
2. Work on a feature branch. Make the smallest change that fixes the cause. Delegate independent work when useful. Never push to the default branch.
3. For code changes, use `deslop` on your changes only. Verify the actual output at the public entry point, then run affected checks. Keep permanent tests that meet the project bar.
4. Run `review-changes loop` with the requested reviewer model. Resolve blockers. Rebase onto the latest base and recheck material changes. Use `--force-with-lease` only for this task's rebased branch.
5. Use `file-pr`. Attach screenshots when useful and supported. Use `babysit-pr` to monitor CI and reviews. Prove fixes before pushing.

## Gate

Verify the latest head on GitHub. Require an open, ready, mergeable PR current with its base, passing required checks, proof for the diff, resolved bot findings and no human change requests. Ignore bot status labels that merely request human review. Never bypass checks.

**Stop.** On user pushback about an open PR, immediately mark it draft and prefix the title with `WIP:` before investigating. Keep auto-merge off and stay out of queues. Hand off unresolved changes as draft. Once resolved and pushed, remove the prefix, mark ready and verify the gate again. Stop watching and report the link, head SHA, review, risks and confirmation that the PR remains open and unmerged.

**Send.** After the gate and any required approval, use the normal merge method. Wait for GitHub to confirm the merge, including queued merges. Report the link, merge commit, proof and decisions.

If blocked, stop watching and ask with the PR link, blocker and recommended next step. Never treat a blocked verification as success.
