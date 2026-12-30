---
name: resolve
description: Use for "resolve this issue", "resuelve este issue", "resolve feature" or "investígalo y abre un PR". For "assess this issue" or "evalúa este issue", recommend only.
---

# Resolve

Use `t3-pstack:poteto-mode` when available.

1. Check the latest target branch (the default branch unless specified), related issues and PRs. Reproduce the problem or define a concrete example of success. If the request is obsolete, already covered or lacks a clear benefit, show the evidence and stop.
2. For bugs, target the root cause. Among complete solutions, prefer the simplest to maintain. If an experiment leaves a material tradeoff, use `t3-pstack:arena` when available. Explain the choice and its downside. Ask about unresolved product decisions. For assessment alone, stop with the evidence and recommendation.
3. Implement the change across affected callers. Verify the original example, run required checks and follow project review rules. For progress updates, explain what changed, why and what remains.
4. When asked to publish, open or update the PR and link any issue. Merge only on explicit request. Choose one path after publishing.
   - **Skip waiting** if requested. Report pending checks.
   - **Monitor the PR** only on request. Follow the `t3-pstack:poteto-mode` Babysit playbook in `drive` mode for reviews and CI.
   - **CI only** by default. Fix in-scope code failures, even pre-existing ones. Push and recheck until green or blocked. Report unrelated, release or infrastructure failures separately.

Fix small related findings in place. For a separate material problem, get independent confirmation and search for duplicates. Link an existing issue or propose one follow-up with expected and observed behavior.

After implementation, show the same example before and after. Link the change and verification. Mention only confirmed problems that remain.
