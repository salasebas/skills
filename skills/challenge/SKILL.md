---
name: challenge
description: Pressure-test a proposed solution before implementation when requested directly or by a workflow. Leave diff review to review-changes.
---

# Challenge a decision

When called from a delivery workflow, skip routine edits and obvious fixes.
Use this check when a plausible alternative could materially affect correctness,
compatibility, security, cost or maintenance. If another workflow such as
`resolve` covers this decision, use its independent challenge once. Revisit
only when new evidence changes the choice.

1. Separate the required outcome from the proposed fix. Check the issue's
   premise against current behaviour. Respect constraints the user has set.
2. Ask one independent agent with fresh context to test the proposal. Give it
   the goal, constraints, proposal and relevant evidence. Ask for the strongest
   concrete objection, the simplest viable alternative (including existing
   behaviour), and what observation would distinguish them. Keep the agent
   read-only and forbid further delegation. If unavailable or disallowed,
   do the comparison yourself and disclose that it was not independent.
3. Check the objection against the evidence. If an unresolved assumption could
   change the choice, run the smallest safe check that distinguishes the options,
   such as a focused reproduction or a short measurement on identical inputs.
   Skip experiments when existing evidence settles the question.
4. Compare viable options against the same requirements and real-world impact.
   Prefer the simplest one that meets them. State the choice, decisive evidence
   and any material uncertainty briefly. If asked only for advice, stop here.
   Otherwise return to the calling workflow within its original permissions.
