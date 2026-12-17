# Loop

Keep the original [scope](../SKILL.md#scope) and base. Include local edits
and untracked files. Record the initial diff size and run relevant checks.
Use a fresh [reviewer](../SKILL.md#reviewer) each round.

## Choose the scope

1. Review the whole change.
2. If the change affects existing public contracts, security, permissions,
   or irreversible effects, review the entire updated diff once more, even after
   approval. Withhold previous findings, verdicts, and fix summaries.
   Reconcile both reports yourself afterward.
3. Otherwise, including after the second full pass, recheck only open or
   disputed blockers and edits affecting behavior, contracts, instructions,
   or what tests prove. Send the delta since review and relevant IDs with
   evidence. Mark each resolved or open. Skip this round if neither applies.

## After each round

[Validate](../SKILL.md#validate-and-report) each finding and severity.
Fix confirmed in-scope Must fix and Should fix issues at the root.
Prove each fix with a reproduction or focused check. Keep a test only
for a distinct regression or contract. Skip optional cleanup.

Rerun affected checks and compare diff size with the original. Stop if
fixes expand scope. Explain the tradeoff.

## Finish

- Require approval of current behavior, all required passes, and no open
  blockers. Reapply the scope rules to edits after approval.
- Allow three rounds total, five for unresolved security, auth, permission,
  data loss, or concurrency risks, or on request.
- Stop unapproved on a failed review, missing approval at the limit,
  a dispute lasting two rounds, or two consecutive rounds finding blockers
  introduced by the preceding fixes. Present evidence and a recommendation.

Report each round's model, scope, and verdict. Give each ID's validated
severity, outcome, and reason. List later edits and push status.
Push only after approval and only on request.
