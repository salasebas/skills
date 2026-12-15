# Loop

Use the same [scope](../SKILL.md#scope) and base for every round.
Record the initial diff size and run the relevant checks. Keep the reviewed
revision distinct from later edits.

Start a fresh [reviewer](../SKILL.md#reviewer) for the whole change.
[Validate](../SKILL.md#validate-and-report) the findings yourself.

1. Fix confirmed Must fix and Should fix findings in scope. Prove each
   fix with a reproduction or focused check. Keep a permanent test when
   it protects a distinct regression or contract. Leave optional cleanup
   out of the loop.
2. Rerun affected checks. Compare the diff size with the starting point.
   If fixes expand the scope, stop and explain the tradeoff.
3. Request another round only for unresolved or disputed blockers or behavior
   changes since review. Send the original scope, changes since the last
   pass, and prior IDs with fixes or objections and evidence. Use a fresh reviewer each round. Review only
   those changes and unresolved IDs. Mark each as resolved or still open.

## Stop conditions

- Stop on approval of the current behavior with no confirmed blockers.
  Cosmetic edits need no new round. Recheck changes to instructions that affect behavior.
- Allow three rounds total. Extend to five for unresolved security, auth,
  permission, data loss, or concurrency risks, or at the user's request.
- Stop if a dispute persists across two rounds or two consecutive rounds
  find blockers introduced by the preceding fixes. Show the evidence
  and recommend a change that addresses the cause.
- A failed review, missing approval, or exhausted budget leaves the work
  unapproved. Report the remaining decision to the user.

Push only after approval and only when requested. Report each round's model
and verdict, each finding's ID, validated severity, outcome and reason,
any edits after review, and whether you pushed.
