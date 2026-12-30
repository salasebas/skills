---
name: resolve-issue
description: Take a GitHub issue through implementation, review and remote CI when asked to resolve it in a PR.
---

# Resolve an issue

1. Check the issue against the latest default branch, related PRs and existing behavior. If it is fixed, obsolete or lacks a concrete benefit, show the evidence and stop before editing.
2. Use `t3-pstack:poteto-mode` when available. Reproduce the problem or define an observable acceptance check. Decide routine details. If competing designs still have material tradeoffs after a focused check, use Arena with Astra and Opus 5.6. Ask before committing to a product choice only the user can make.
3. Fix the cause. Run focused checks and follow the project's review rules. Leave the full suite to CI.
4. With publication authorized, open a PR linked to the issue. Watch remote checks on the latest head. Fix confirmed code failures, including pre-existing ones within scope. Push authorized fixes and watch each new head until code checks pass or a blocker remains. Report unrelated failures and release or infrastructure blockers. Never merge.

Keep small related fixes in the PR. Open a follow-up only with permission, independent confirmation of a material separate problem and a search for duplicates.

Show before and after with the same example, link the PR and verification, and name any remaining blocker.
