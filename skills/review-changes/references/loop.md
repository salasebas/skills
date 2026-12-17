# Loop

Use the same [scope](../SKILL.md#scope) and base for every round.
Record the initial diff size and run the relevant checks. Keep the reviewed
revision distinct from later edits.

Start a fresh [reviewer](../SKILL.md#reviewer) each round.

## Review scope

1. Review the whole change against the base.
2. After addressing the first round, review the whole updated change
   against the same base, even if the first reviewer approved. Give the
   reviewer the original intent, exclusions, and current check results.
   Withhold prior verdicts, findings, and fix summaries until the reviewer
   returns. Then reconcile both reports and verify each earlier fix yourself.
3. For later rounds, review only changes since the last pass and unresolved
   or disputed blockers. Send the original scope, the delta, and relevant
   IDs with fixes or objections and evidence. Mark each ID resolved or open.

## After each round

[Validate](../SKILL.md#validate-and-report) the findings yourself.

1. Fix confirmed Must fix and Should fix findings in scope. Prove each
   fix with a reproduction or focused check. Keep a permanent test when
   it protects a distinct regression or contract. Leave optional cleanup
   out of the loop.
2. Rerun affected checks. Compare the diff size with the starting point.
   If fixes expand the scope, stop and explain the tradeoff.
3. After both full reviews, request another round only for unresolved or
   disputed blockers or edits that affect behavior, public contracts,
   instructions, or what the tests prove. Apply this rule to edits made
   after approval too.

## Stop conditions

- Stop on approval of the current behavior once both full reviews are
  complete and no confirmed blockers remain. Cosmetic edits need no new round.
- Allow three rounds total. Extend to five for unresolved security, auth,
  permission, data loss, or concurrency risks, or at the user's request.
- Stop if a dispute persists across two rounds or two consecutive rounds
  find blockers introduced by the preceding fixes. Show the evidence
  and recommend a change that addresses the cause.
- A failed review, missing approval, or exhausted budget leaves the work
  unapproved. Report the remaining decision to the user.

Push only after approval and only when requested. Report each round's model,
scope (full or incremental), and verdict. Give each finding's ID, validated
severity, outcome, and reason. List edits after review and say whether you pushed.
