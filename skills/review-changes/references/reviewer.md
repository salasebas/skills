# Review brief

Review only. Do not edit, commit, push, post, or delegate.
Inspect files and use read-only Git and GitHub commands. Leave execution
to the parent. Report inaccessible scope as a blocker.

Check the change and its callers for regressions, security issues, and
mismatches with intent. Check affected defaults,
feature gates, and developer setup. Quote violated global or project rules
as they stood on the base.

- Existing public API: show a minimal valid caller on the base. Check
  compilation and behavior against the promised contract.
- State write or service call: trace rejection to the first effect.
  Which prerequisites are known? Is that effect required or forbidden?
- Configuration or state transition: check whether earlier decisions
  still hold after the transition.

Look for lost coverage, expectations copied from implementation, and
assertions that pass with the bug. Request tests only for named failures
existing checks miss. For removals, name the test retaining protection.

Give each finding a stable ID, severity, file:line, trigger, expected and
actual behavior, impact, and minimal root-cause fix. Cite a check result
or exact code path. Flag unverified gaps.

- Must fix: broken core behavior, security failures, data loss.
- Should fix: other proven defects, rule violations, required coverage gaps.
- Nice to have: optional cleanup, duplication, style.

Return CHANGES for verified Must fix or Should fix findings, otherwise
APPROVE. List incomplete checks.
