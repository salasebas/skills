# Loop

Keep the original [scope](../SKILL.md#scope) and base, including local edits
and untracked files. Record the initial diff size. If the diff adds or
changes code comments or diagnostic suppressions, run `no-comments` once
on that scope before the first review. Run relevant checks on the result.

Assign the first round using [Reviewer](../SKILL.md#reviewer).
Parallel reviews count as one round and require unanimous approval.
Save each round's revision or diff for comparison.

## After each round

[Validate the findings](../SKILL.md#validate-and-report).
Use saved diffs to distinguish missed defects, incomplete fixes, and
regressions. Check [stop conditions](#stop-conditions) before editing.

Fix only confirmed, in-scope Critical and Important issues at the root.
Prefer narrowing or removing the change when that still meets the request.
If the same cause survives a fix, give a fresh agent the original intent,
failed diff, and evidence. Have it test the assumption behind the fix
before trying again. Keep the reviewer independent.

Use focused checks to verify the fix, related paths, and a valid case
the fix could break. Confirm the checks ran. Keep a permanent test only
for a distinct regression or contract.

Rerun affected checks and compare diff size with the original.

## Follow-up rounds

**Second full review.** Run this pass once, even after approval, when
any of these conditions first applies.

- The change affects an existing public contract, security, or permissions.
- A failure could cause harm that reverting the change cannot undo.
- A fix invalidates an assumption elsewhere in the change or in a caller.

Give each fresh [reviewer](../SKILL.md#reviewer) the entire updated diff.
Withhold prior findings, verdicts, and fix summaries.
Then reconcile the reports and verify earlier fixes.

**Incremental review.** After the required full passes, request another
round only for open or disputed blockers or edits affecting behavior,
contracts, instructions, or what tests prove. Send the original scope,
the delta since review, and relevant IDs with evidence. Ask the reviewer
to check the delta and affected callers for regressions and mark each
ID resolved or still open.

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
