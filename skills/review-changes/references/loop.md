# Loop

Keep the original [scope](../SKILL.md#scope) and base, including local edits
and untracked files. Record the initial diff size. If the diff adds or
changes code comments or diagnostic suppressions, run `no-comments` once
on that scope before the first review. Run relevant checks on the result.

Send the whole change to a fresh [reviewer](../SKILL.md#reviewer).
Save each round's revision or diff for comparison.

## After each round

[Validate](../SKILL.md#validate-and-report) findings and severity yourself.
Fix only confirmed, in-scope Critical and Important issues at the root.
Prove each fix with a reproduction or focused check. Keep a permanent test
only for a distinct regression or contract.

Rerun affected checks and compare diff size with the original.

## Follow-up rounds

**Second full review.** For changes to existing public contracts, security,
permissions, or irreversible effects, send the entire updated diff to a
fresh reviewer once more, even after approval. Withhold prior findings,
verdicts, and fix summaries. Then reconcile both reports and verify earlier fixes.

**Incremental review.** After the required full passes, request another
round only for open or disputed blockers or edits affecting behavior,
contracts, instructions, or what tests prove. Send the original scope,
the delta since review, and relevant IDs with evidence. Ask the reviewer
to check only those changes and mark each ID resolved or still open.

## Stop conditions

- Require reviewer approval of current behavior, all required passes, and
  no open blockers. Cosmetic edits need no new round.
- Allow three rounds total, five for unresolved security, auth, permission,
  data loss, or concurrency risks, or on request.
- Stop without approval if fixes expand scope, a review fails, the budget
  runs out before approval, a dispute lasts two rounds, or two consecutive
  rounds find blockers introduced by the preceding fixes. Show the evidence
  and recommend a decision.

## Report

Report each round's model, scope, and verdict. Give each ID's validated
severity, outcome, and reason. List later edits and push status.
Push only after approval and only on request.
