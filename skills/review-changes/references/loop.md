# Loop

The parent chooses each round's scope, validates findings, and fixes defects.
Keep the original [scope](../SKILL.md#scope) and base. Include local edits
and untracked files. Record the initial diff size and run relevant checks.

## First round

Send the whole change to a fresh [reviewer](../SKILL.md#reviewer).
Record the revision or diff each reviewer saw so later edits stay distinct.

## After each round

[Validate](../SKILL.md#validate-and-report) each finding and severity.
Fix confirmed in-scope Must fix and Should fix issues at the root.
Prove each fix with a reproduction or focused check. Keep a test only
for a distinct regression or contract. Skip optional cleanup.

Rerun affected checks and compare diff size with the original.

## Choose the next round

Subject to the stop conditions below, use a fresh reviewer for each pass.

- **Second full review.** If the change affects existing public contracts,
  security, permissions, or irreversible effects, send the entire updated
  diff once more, even after approval. Withhold prior findings, verdicts,
  and fix summaries. Afterward, reconcile both reports and verify each
  earlier fix yourself.
- **Incremental review.** Once the required full passes are complete,
  recheck only unresolved or disputed blockers and edits affecting behavior,
  contracts, instructions, or what tests prove. Send the original scope,
  changes since the last review, and relevant IDs with fixes or objections
  and evidence. Ask the reviewer to mark each ID resolved or still open.
  Skip this pass if neither blockers nor material edits remain.

## Stop conditions

- Stop approved only after all required passes, approval of the current
  behavior, and no open blockers. Recheck material edits after approval.
  Cosmetic edits need no new round.
- Allow three rounds total, five for unresolved security, auth, permission,
  data loss, or concurrency risks, or on request.
- Stop unapproved if fixes expand scope, a review fails, a required pass or approval
  is missing at the limit, a dispute lasts two rounds, or two consecutive
  rounds find blockers introduced by the preceding fixes. Explain the
  evidence, tradeoff, and decision left to the user.

## Report

Report each round's model, scope, and verdict. Give each ID's validated
severity, outcome, and reason. List later edits and push status.
Push only after approval and only on request.
