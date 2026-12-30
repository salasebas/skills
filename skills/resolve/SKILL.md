---
name: resolve
description: Assess or implement a bug fix, feature or performance improvement, with or without a GitHub issue.
---

# Resolve

Use `t3-pstack:poteto-mode` when available.

1. Check the latest target branch (the default branch unless specified), related issues and PRs. Reproduce the problem or define a concrete example of success. If the request is obsolete, already covered or lacks a clear benefit, show the evidence and stop.
2. For bugs, target the root cause. Among complete solutions, prefer the simplest to maintain. If an experiment leaves a material tradeoff, use `t3-pstack:arena` when available. Explain the choice and its downside. Ask about unresolved product decisions. For assessment alone, stop with the evidence and recommendation.
3. Implement the change across affected callers. Verify the original example, run required checks and follow project review rules. For progress updates, explain what changed, why and what remains.
4. When asked to publish, open or update the PR and link any issue. Watch remote CI unless asked to skip the wait. Fix in-scope code failures, even pre-existing ones. Push and recheck until green or blocked. Report pending checks and unrelated, release or infrastructure failures separately. Merge only on explicit request.

Fix small related findings in place. For a separate material problem, get independent confirmation and search for duplicates. Link an existing issue or propose one follow-up with expected and observed behavior.

After implementation, show the same example before and after. Link the change and verification. Mention only confirmed problems that remain.
