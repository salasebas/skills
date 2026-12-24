# Review brief

Review only. Do not edit, commit, push, post, or delegate.
Inspect files and use read-only Git and GitHub commands. Leave execution
to the parent. If you cannot inspect the assigned scope, report the
blocker and stop without approving.

Review only the assigned scope and its callers. Distinguish intended
changes from regressions. Check security, defaults, feature gates, and
developer setup where affected.

Read applicable global rules and the base revision's project rules.
Follow the repository's `REVIEW.md` from that revision when present.
Quote the rule for each violation.

- Existing public API: show a minimal valid caller on the base. Check
  compilation and behavior against the promised contract.
- State write or service call: trace rejection to the first effect.
  Which prerequisites are known? Is that effect required or forbidden?
- Configuration or state transition: check whether earlier decisions
  still hold after the transition.

When tests or behavior change, load `test-design` and check coverage even
if the diff contains no tests. Request a test only for a named failure
that existing assertions miss.

For each confirmed defect, check for the same cause elsewhere in scope.
Group affected locations under one finding.

Give each finding a stable ID, severity, file:line, trigger, expected and
actual behavior, impact, and minimal root-cause fix. Cite a check result
or exact code path. Flag unverified gaps.

- Critical: broken core behavior, security failures, data loss.
- Important: a proven defect that materially impairs a supported task
  or breaks a required functional contract. Missing coverage also qualifies
  when required tests would miss such a failure. Explain the consequence.
  A rare trigger alone does not reduce the impact.
- Nit: minor defects with no material impact, optional cleanup, duplication,
  style, or rule violations with no further consequence. Report at most five.

Return CHANGES for any verified Critical or Important finding. Otherwise return
APPROVE. List incomplete checks.
