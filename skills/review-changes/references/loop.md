# Loop

Use a reviewer to review your code in a loop.

Make the fewest changes that fix each finding at its root cause. Be careful
of scope creep and don't be scared to push back.

## Budget

- Default: 3 rounds total. Round 1 is full. Later rounds check only
  changed code and open findings.
- Extend to 5 only for security, permissions, auth, data loss, or
  state/concurrency, while a Must fix or Should fix stays open with evidence. Or when
  the user asks.
- Stop when no validated Must fix or Should fix remains. Optional tests, fixture
  cleanup, style, declined findings, comment, doc, or format-only fixes, and
  deleting or trimming low-value tests need no new round.
- One reviewer only. The reviewer must not start subagents or reviewers.
- Keep a ledger. Per round: model and verdict. Per finding: id, what it is
  in a few words, validated severity, and outcome (`fixed`, `declined`,
  `disproved`, or `unverified`) with its reason. When your severity differs
  from the reviewer's, give both and say why in one sentence. Never guess it.

## 1. Scope

Find the scope as in [Scope](../SKILL.md#scope). Use one diff command all rounds. Do not send code this change breaks.

## 2. Start the reviewer

Start one every round as in [Reviewer](../SKILL.md#reviewer).

## 3. Answer findings

Check each finding and its severity yourself, as in
[Validate](../SKILL.md#validate).

- Agree: root-cause fix, least code. Prefer delete or narrow over new lock, cache,
  helper, or option. Fix the case that happened and prove the fix (repro,
  throwaway test, or runtime check). Commit a permanent test only if it
  clears the repo's testing bar; delete throwaway repro tests after
  verifying. Never add tests to satisfy a Nice to have or optional suggestion.
- Disagree: say why, with evidence (file:line, test, output).
- Out of scope or Nice to have: decline in one line. List as follow-up.

Update the ledger. Re-run checks and `git diff --shortstat <base>`. If
review grew the diff, cut first. Do not agree just to end the loop.

## 4. Next round

Start one only if budget remains, the loop is not chasing (see 5), and one of
these holds: a validated Must fix or Should fix is open, behavior code
changed, or approval does not cover the current behavior diff. Send the brief,
the ledger (`fixed:` / `disagree:` / `declined:` + evidence), the same base
diff, and the change since last round. Tell the reviewer: open ids and changed code only.
Mark each old id `resolved` or `still open: <reason>`.

## 5. Stop and ship

Agreed: APPROVE on the current behavior diff, no Must fix or Should fix open,
no concern of your own. Stuck: an item stays disputed after two replies,
or budget ends. Show both sides in 2-3 lines each. The user decides.
Budget end is not approval.

Chasing: two rounds in a row found a Must fix or Should fix in code the
previous fix added. Stop patching. Show the user those findings with the
fixes they landed in, and propose a design that removes the whole class of
case. The user decides.

Do not push during the loop. Push after agreement only if the user asked
to push, ship, or update the PR.

Report: the ledger, and whether you pushed. Fixes made after the last round have not been reviewed: say so, and never present them as reviewed.
