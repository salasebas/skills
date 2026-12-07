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
  cleanup, style, declined findings, and comment, doc, or format-only fixes
  need no new round.
- One reviewer per round. When the user names two reviewer models, start
  both for round 1 at the same time, wait for both, and fix their findings
  in one pass. Later rounds use the first model named. The reviewer must not
  start subagents or reviewers.
- Keep a ledger. Per round: model, minutes, verdict. Per finding: id, round,
  model, reviewer severity, validated severity, status (`confirmed`, `unverified`,
  `disproved`), outcome. When the severities differ, say why in one
  sentence. Never guess it.

## 1. Scope

Find the scope as in [Scope](../SKILL.md#scope). Use one diff command all rounds. Do not send code this change breaks.

## 2. Start the reviewer

Start one every round as in [Reviewer](../SKILL.md#reviewer).

## 3. Answer findings

Check each finding and its severity yourself, as in
[Validate](../SKILL.md#validate).

- Agree: root-cause fix, least code. Prefer delete or narrow over new lock, cache,
  helper, or option. Fix the case that happened. Add one focused test
  that fails without the fix, if intent needs it.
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

Report: the ledger, what the reviewer changed, diff size before/after, fixed and
declined findings with reasons, pushed or not. Fixes made after the last round have not been reviewed: say so, and never present them as reviewed.
