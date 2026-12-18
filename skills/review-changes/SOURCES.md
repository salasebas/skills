# Sources

## Current workflow

The coordinator owns scope, validation, reporting, and publication.
[The brief](references/reviewer.md) is local wording. A reviewer gets
that brief without the coordinator instructions or the full test audit.
Check rules at the base revision so a patch cannot waive its own checks.
See [Anthropic on verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/).

[Loop](references/loop.md) adapts [sol-loop](https://github.com/t3dotgg/tstack/blob/b4260d887cf2/skills/sol-loop/SKILL.md).
Keep the round limits, fresh reviews of changed behavior, evidence for
disagreements, and the local stop rule for regressions in successive fixes.
Optional cleanup does not trigger a round. [Tests reviewer](references/tests.md)
still works without the global rules.

Unlike sol-loop, a change to an existing public contract, security,
permissions, or irreversible effects gets a second independent full pass.
Fresh reviews found missed defects in [#1623](https://github.com/salasebas/saml-rs/pull/1623)
and [#1622](https://github.com/salasebas/saml-rs/pull/1622). Both changed
the reviewer model and scope. Neither isolates the effect of a second pass.
The [comparison of caller and rejection checks](../../experiments/review-changes-162/REPORT.md) was inconclusive. With and without those checks, Astra found both regressions and approved both controls.

A December 2026 comparison used Opus 5.5 at high effort on six historical
regressions. The short Sol prompt found four. The previous workflow found
three and partially identified a fourth, but caught both planted rule
violations. One run per case cannot establish a winner. The comparison
did not test this brief or repair loops.

## Previous workflow and attribution

The following notes record the [previous version](https://github.com/salasebas/skills/tree/e1169c1/skills/review-changes),
including its original file names, pinned sources, experiments, and licenses.
Its copy instructions apply to that version only. For the current version,
compare upstream changes against the local brief, loop, and audit separately.
Keep only changes that address a demonstrated failure.

### Pinned upstream files

Each row is one upstream file, the commit that last changed it when it was copied, and where its text lives here.

| Upstream file | Pinned commit | Copied into | Licence |
| --- | --- | --- | --- |
| [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) `skills/code-review-and-quality/SKILL.md` | `28f435ea69a7` (2026-09-26) | `SKILL.md`, `references/instructions.md` | MIT, Copyright (c) 2025 Addy Osmani |
| [`cursor/plugins`](https://github.com/cursor/plugins) `thermos/skills/thermos/SKILL.md` | `5080d38e4c52` (2026-05-28) | `SKILL.md` | MIT, Copyright (c) 2026 Cursor |
| [`garrytan/gstack`](https://github.com/garrytan/gstack) `review/SKILL.md` | `5d647455f21e` (2026-10-11) | `SKILL.md` | MIT, Copyright (c) 2026 Garry Tan |
| `cursor/plugins` `thermos/skills/thermo-nuclear-review/SKILL.md` | `5102244dabd6` (2026-05-28) | `references/bugs.md` | MIT, Copyright (c) 2026 Cursor |
| `cursor/plugins` `thermos/skills/thermo-nuclear-code-quality-review/SKILL.md` | `5102244dabd6` (2026-05-28) | `references/instructions.md` | MIT, Copyright (c) 2026 Cursor |
| [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail) `skills/ponytail-review/SKILL.md` | `2a1fe842d078` (2026-10-08) | `SKILL.md` | MIT, Copyright (c) 2026 DietrichGebert |
| [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack) `skills/sol-loop/SKILL.md` | `1a1d7b076a63` (2026-12-05) | `references/loop.md` | MIT, Copyright (c) 2026 Theo Browne |
| [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official) `plugins/code-review/commands/code-review.md` | `c905cd8fec34` (2026-10-26) | `SKILL.md`, `references/bugs.md`, `references/instructions.md` | Apache-2.0, see [`LICENSES/Apache-2.0.txt`](../../LICENSES/Apache-2.0.txt) |

### What each part takes

| Part | Upstream |
| --- | --- |
| `SKILL.md`: opening line, scope default, "Validate" bullets, "Report" format | `ponytail-review` |
| `SKILL.md`: approval standard, "Lead with what matters", the three bullets after it; `references/instructions.md`: "Structural Remedies" | `code-review-and-quality` |
| `SKILL.md`: "Workflow" steps 1 and 2, and the two reviewer descriptions in step 3 | `thermos` |
| `SKILL.md`: three "Validate" bullets on quoting the code | gstack `review/SKILL.md`, "Pre-emit verification gate" |
| `references/bugs.md`: opening, side effects, devex, feature leak, intended breakage, over-reporting, "Before you report" | `thermo-nuclear-review` |
| `references/bugs.md`: the line on code the intent does not need; `SKILL.md`: "Reviewer"; `references/loop.md` | `sol-loop` |
| `references/bugs.md`: the line on linters; `references/instructions.md`: opening; `references/post-to-github.md`: the bullets | `/code-review` |
| `references/instructions.md`: the presumptive-blocker line | `thermo-nuclear-code-quality-review` |

### Local edits

These are the only places where the text differs from upstream, beyond deleted sentences. Reapply them after every update and add no others.

- Heading levels are shifted so each file has one title.
- "Post to GitHub" lives in `references/post-to-github.md`, because only a review the user asks to post needs it.
- "Workflow" step 3 adds a line that sends the UI part of a change to the installed design review skills, because none of the upstream reviews covers interface design.
- Where upstream asks for the smallest or most minimal fix (the "Validate" bullet in `SKILL.md`, and "Loop"), the text asks for the root-cause fix with the least code. Lauren Tan [warned on 2026-11-14](https://x.com/poteto/status/2121646643124809848) that asking agents for the smallest change produces band-aids that later agents copy.
- "Reviewer" in `SKILL.md` holds what every path needs: when to start a reviewer, the routes, the model and the brief. The reviewers stay in `references/`, so a session that only starts a reviewer does not load them.
- In "Report", "Very simple English" reads "Very simple language".
- The reviewers say "the change" where upstream says "this PR" or "the branch", and Critical where it says High priority, so one skill serves any scope and one scale.
- "Before you report" gathers the bugs reviewer's "Final Response" and "Critical Rules", and no longer names BugBot.
- The three quoting bullets drop gstack's confidence score. An unverified finding follows the existing completion rule: it is dropped or named under `Not checked`.
- "Reviewer" lets the review run read-only `git` and `gh`, where the brief forbade all network commands while the PR scope and discussion steps need `gh`.
- In "Loop", Sol reads "the reviewer" and the blocker / should / nit labels read Critical / Important / Nit. The T3 tool details (`orchestrator_capabilities`, IDs, `clientRequestId`), the Sol default, the `git fetch` base rules and usage reporting are gone. "Scope" points to this skill's Scope, and "Reviewer" holds the routes and the model order: see "Reviewer model". The brief asks for this skill's Workflow where `sol-loop` gives its own review rules, and the report adds that fixes after the last round are unreviewed.
- In "Loop", the ledger gains a line per round and the report leads with the ledger. See "Loop changes from #104".

Written for this repo, with no upstream: the scope commands and the rule for a revision that is not checked out, the concrete case for a structure finding, the validation completion rule, Workflow steps 6 and 7, the "Coverage" and moved-code sentences in `references/bugs.md`, the lines around the brief in "Reviewer", the end of a single pass under "Loop" (from [#72](https://github.com/salasebas/skills/issues/72)), and the opening, the `gh api` line and the payload notes in `references/post-to-github.md`.

Also written for this repo: "Tests audit" in `SKILL.md` and all of `references/tests.md`, from [#80](https://github.com/salasebas/skills/issues/80). The test rules in `rules/AGENTS.md` ([#79](https://github.com/salasebas/skills/issues/79)) apply when tests are written; `references/tests.md` is the review lens and stands on its own, so the skill works for someone who installs it without those rules. Its checks rest on these sources:

- Hora and Robbes, [Are Coding Agents Generating Over-Mocked Tests?](https://arxiv.org/abs/2602.00409), MSR 2026: agent commits add mocks more often than human ones. Frequency does not make a single mock wrong, so check 4 asks for the skipped interaction.
- Kun Chen's [deepswe run](https://x.com/kunchenguid/status/2108030810691629403), 2026-10-07: banning the agent from writing tests did not lower its success rate, and most of its tests restated the implementation. One task at a time, so it measures no regression value and no end-to-end tests. Check 1, on where the expected result comes from.
- Momentic, [Your coding agent shouldn't grade its own homework](https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework), 2026-11-13: a human audit of 1,000 agent-written unit tests in its own monorepo kept 9.6% as useful; 22.8% duplicated coverage and 22.4% leaned on mocks. Momentic sells end-to-end testing. Checks 4 to 6.
- Simon Willison, [Agentic manual testing](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/): unit tests from red/green TDD, plus checks of the running program, with what they find turned into permanent tests. Checks 3 and 5.

Issue #80 lists further studies (Hamidi et al., Yoshimoto et al., NIST) with their limits. None of these sources sets a ratio of unit, integration and end-to-end tests, so the file sets none.

Left out of the cut on purpose, for size: thermos's "Over-reporting" second sentence.

### Quality rules in AGENTS.md

Standards 0 to 6 of `thermo-nuclear-code-quality-review`, and gstack's "Enum & Value Completeness" as a rule for writing code, live in the "Code quality" section of this repo's [`rules/AGENTS.md`](../../rules/AGENTS.md), in that file's words: they apply whenever code is written, not only when it is reviewed. The structure reviewer became the instructions reviewer (`references/instructions.md`): like the `CLAUDE.md` compliance agents of Anthropic's `/code-review`, it checks the change against the loaded `AGENTS.md` and `CLAUDE.md`, code-quality rules included, and keeps the remedies and the presumptive-blocker line. Its opening is `/code-review`'s wording with `CLAUDE.md` read as the instruction files, and the global instructions added, since they apply to every path. Standard 7, on sequential orchestration and non-atomic updates, is dropped: it is system design more than everyday code, and the bugs reviewer covers half-applied state. The type rules of standard 5 are in the language skills (`typescript-development`, `python-development`); only its rule against silent fallbacks is in `AGENTS.md`. Anthropic's `/code-review` works the same way: it flags quality only when `CLAUDE.md` asks for it.

### Convergence

Step 5's one finding per class of bug comes from the Claude Code team's [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/) (2026-10-15), written in this repo's words. The same post caps review at three rounds and re-reviews only the diff after the first, as `sol-loop` does: the team saw an agent author and an agent reviewer run more than fifty rounds on one pull request, and about 59% of what the reviewer kept flagging was code it had already seen on the first pass.

### Loop changes from #104

[#104](https://github.com/salasebas/skills/issues/104) comes from seven `better-auth-rb` pull requests (#302 to #309) reviewed in loop mode on 2026-11-25: 14 rounds with Claude Opus 5.5 and 30 with GPT-6.2 Astra, one model after the other. Written for this repo:

- "Reviewer" sends the brief verbatim. Agents that reworded it dropped "Run only read-only git and gh commands", and the Opus reviewers then ran tests, linters, and probe scripts in 5 of the 7 changes.
- "Validate" checks a finding against the source of truth the project names. The repository is a port of a pinned upstream release, and all 47 findings were fixed, none checked against that release.
- "Chasing" in `references/loop.md` stops a loop whose fixes keep producing the next finding, and "Next round" starts none while it holds. On #309, five of the second reviewer's six later findings were in code the fix before had added, and the budget ended with two open.
- The ledger records each round's model and verdict, and each finding with what it is and its outcome, and it is the report, because the per-round data had to be read out of reviewer transcripts. Minutes, the reviewer's severity when it matches yours, the status column, and the diff size were dropped: a coordinator cannot time a delegated round, and the rest repeated the outcome or added no decision for the user.

### Left out on purpose

- From `code-review-and-quality`: the five review axes and their question lists, tests first, verify the verification, change sizing, dead code hygiene, dependency discipline, the multi-model review pattern, review speed, handling disagreements, change descriptions, the severity prefix table, the review checklist, common rationalisations, red flags, and the `references/` checklists. See "Why the reviewers are short".
- From `thermo-nuclear-code-quality-review`: the primary questions, the list of what to flag, the list of preferred remedies, and the review tone phrases. Its standards and the Approval Bar list moved out: see "Quality rules in AGENTS.md".
- From `ponytail-review`: the `shortcut:` comment convention and the `Lean:` line.
- From `sol-loop`: the T3 tools, the default to Sol, and the token usage line. From its 2026-12-05 update, the brief's line against asking for permanent tests on rare cases, and the rule that a bare "add a test" ask is a nit: `references/tests.md` already makes a missing test Important only when it protects a named regression or contract that existing assertions miss.
- From gstack `review/checklist.md`: "Enum & Value Completeness" and "Gate Integrity". A blinded ablation on 2026-12-08 (Claude Sonnet, three runs per condition, a planted change with a new enum value missed by an unchanged consumer, and a skipped test hiding a bug) found both defects in 3 of 3 runs with no skill at all. Under the rule registered before the runs, text whose target the model already catches without it is deleted. Restore a section with a case where the model misses its target without it.
- From Anthropic's `/security-review`, a `references/security.md` was tried and dropped: see the comparison under "Why the review does not delegate".

### Why the reviewers are short

The question lists and checklists were removed after two comparisons on merged pull requests, run on 2026-10-10 with one reviewer per variant and no repeats. Each finding was checked against the code afterwards.

| Round | Pull requests | Bugs, confirmed: with lists | Bugs, confirmed: short | Tokens per bugs review |
| --- | --- | --- | --- | --- |
| 1, default effort | `saml-rs` #166 and #178, `better-auth-rb` #98 | 3 of 5 | 7 of 7 | 95k against 91k |
| 2, `high` effort | `compitienda` #1569 | 5 of 5 | 5 of 5 | 146k against 150k |

Each variant found one real defect the other missed, which is within the noise between runs. The structure reviewers agreed on four of five findings in round 2. The lists added no finding and no saving, so the short files win on upkeep. Before adding a list back, run the same comparison.

The structure reviewer in round 1 carried three of the eight code-quality standards; round 2 used all eight.

### Why the review does not delegate

`thermos` launches each reviewer as a subagent. This skill reviews in the session that was asked for the review. A session that wrote the change starts one reviewer subagent: see "Reviewer" in `SKILL.md`.

The comparison ran on 2026-10-10 and 2026-10-11 with Grok CLI (`grok-4.7-build-fast`) and the same reference files. Two pull requests have a documented defect: `mastodon/mastodon` #34489 (a scope removed while a caller remains) and #27511 (GHSA-ww85-x9cp-5v24, a record loaded without an owner scope). The third is a private 4,600-line pull request where two findings had recurred across earlier runs; the count below is for the one that recurred most.

At `high` effort, averaged over the three pull requests:

| How the review ran | Runs | Found the known defect | Minutes | Cost, USD API-equivalent |
| --- | --- | --- | --- | --- |
| In the session | 6 | 6 of 6 | 13 | 1.76 |
| One subagent follows both files | 3 | 3 of 3 | 19 | 3.25 |
| Two subagents, one per file | 4 | 4 of 4 | 22 to 34 | 3.3 to 4.1 |

In the session, by effort, one run per pull request at `medium` and `low`:

| Effort | Found the known defect | Minutes | Cost, USD API-equivalent |
| --- | --- | --- | --- |
| `high` | 6 of 6 | 10 to 16 | 1.76 |
| `medium` | 3 of 3 | 6 to 11 | 1.59 |
| `low` | 3 of 3 | 2 to 10 | 0.54 |

Delegating did 2.5 to 4 times the work for the same result: each subagent re-read the diff and the surrounding files, and the session that launched it re-read the code again to validate findings it had not investigated. Hits were counted by matching the defect's file and symbol in the report. Every run started from a clean session, so none measured a session reviewing its own change.

The [first 2026-10-29 round for #53](https://github.com/salasebas/skills/blob/08096e507ade1442e52b16fb67eb085540b8c6a5/experiments/review-changes-53/REPORT.md) repeats the question with this candidate's instructions reviewer instead of the old structure reviewer, using `gpt-6.1-sol` at `high` effort. One paired run on each of five cases found both known Mastodon defects in both variants. The one-session variant reported all five clear planted violations and one additional real defect that two reviewers omitted; two reviewers reported four of the five clear violations. Across the five cases, the one-session variant had 15 distinct confirmed problems and two reviewers had 13, excluding an ambiguous synthetic file-size finding. Two reviewers used 4.31 times the total tokens, or 2.28 times when cache-hit input is excluded, and summed review durations were 8.18 versus 9.72 minutes. This small comparison supports keeping the sequential default; it does not measure loop passes or self-review.

A [second round](https://github.com/salasebas/skills/blob/08096e507ade1442e52b16fb67eb085540b8c6a5/experiments/review-changes-53/ROUND2.md) uses the same cases, prompts, fixture, and model with new sessions. It ends at 15 confirmed problems each: two reviewers add two instruction findings but again omit the cross-API bug and narrative comment. They use 4.30 times the total tokens, or 2.31 times with cache-hit input excluded. Across both rounds, each variant finds fifteen distinct problems at least once, with two unique to each. The differing findings do not establish a general recall winner; the sequential workflow remains the cheaper default.

The loop is that unmeasured case: the session would re-review code it has just written, with its own conclusions still in context. So every round goes to a new reviewer subagent, as `sol-loop` does with a separate reviewer model. This rests on that reasoning (anchoring), not on a comparison here; none has been run on loop rounds.

The reviewer prefers another model after a run on 2026-10-29 in T3 Code: three merged `compitienda` pull requests (#1962, #1935, #1917), one run per reviewer model, each started by a GPT-6.1-Sol coordinator through `delegate_task` and its findings confirmed by that coordinator. Of seven distinct problems, a GPT-6.1-Sol reviewer found 2, GPT-6-Astra 4 and Claude Opus 5.5 6; Sol approved two pull requests that had confirmed problems. Opus took 2.7 to 12.5 minutes, the others 1.5 to 3.7. One run per cell, so this sets a default, not a ranking.

The split into a shared `SKILL.md` and reference files ran on 2026-10-30 and 2026-10-31 in T3 Code: two merged `compitienda` pull requests (#1754, authorization, and #1985, inventory), one run per model and variant, Grok 4.7 Fast and Gemini 3.8 Flash at high effort. Findings were confirmed by reading the code at the pull request's head. The new variant then also carried a `references/security.md` copied from Anthropic's `/security-review`, loaded for #1754. On #1985 the new variant did at least as well as the old one. On #1754, where that file loaded, both models reported less than with the old skill, and the file added no finding. Its goal is high confidence and little noise, which may carry over to the rest of the review, so it is out. One run per cell: this does not prove the file hurts, only that it earned no place. Gemini's first runs came after this skill had cut upstream's thoroughness lines. Those lines are back because they are upstream's text, not because the rerun proved them.

### Reviewer model

From [#81](https://github.com/salasebas/skills/issues/81): capability first, then independence. The old order, another vendor first, could pick a weaker reviewer only because its vendor differed, while the 2026-10-29 run above had the most capable reviewer find the most problems. Another model family breaks ties among comparable models. With no other model, a second copy of the session's model adds no independence, so the session reviews and says so. The rule names no model, so it does not go stale with the catalog; the reviewer line in `rules/AGENTS.md` says the same.

### How to update from upstream

1. For each row of "Pinned upstream files", get the commit that last changed the file:

   ```bash
   gh api "repos/<owner>/<repo>/commits?path=<path>&per_page=1" --jq '.[0].sha'
   ```

   If it starts with the pinned commit, that file has not changed; skip it.
2. For a file that changed, read what changed since the pin:

   ```bash
   gh api "repos/<owner>/<repo>/compare/<pinned>...<new>" --jq '.files[] | select(.filename == "<path>") | .patch'
   ```

3. Paste the new upstream wording over the matching section here. Copy and paste; do not reword.
4. Reapply only the edits listed under "Local edits". If upstream added a section, decide whether it belongs here or under "Left out on purpose", and record the decision in this file.
5. Update the pinned commit and date in the table.

## MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
