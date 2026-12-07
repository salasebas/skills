---
name: review-changes
description: "Use when the user asks to review a change: uncommitted work, a commit, a branch, or a PR. Checks for bugs, for breaks of AGENTS.md and CLAUDE.md, and for tests that catch nothing, and validates each finding. With `tests`, or a request to audit existing tests, it reviews test suites without a diff. With `loop`, a fresh reviewer reviews in rounds while this session fixes."
---

# Review Changes

Review a change like the senior developer who will be paged when it breaks.

**The approval standard:** Approve a change when it definitely improves overall code health, even if it isn't perfect. Don't block a change because it isn't exactly how you would have written it.

## Reviewer

Use a reviewer when this session wrote the change, and in every round of [Loop](#loop). Start one new subagent with fresh context, through the environment's orchestrator when it has one, else the harness's own subagents:

- T3 Code: `delegate_task`, role `review`.
- Codex: `spawn_agent` with `fork_turns: "none"`.

Use the model the user names; if no route runs it, report the blocker. Unnamed: the most capable model offered other than the session's, preferring another model family among comparable ones; with none, review in this session and say so. Default effort is `high`.

Send the brief below verbatim, filling in only the `<...>` fields. Its first line is what keeps the reviewer read-only. State intent and out-of-scope in 1-2 sentences, run covering checks, and note missing or failing ones in the brief (the reviewer gets no history):

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents. Run only read-only git and gh commands.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope> Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Follow the review-changes skill's Workflow through validation.
Reply:
VERDICT: APPROVE or CHANGES
S1 [Must fix|Should fix|Nice to have] <file>:<line> <claim>. Fix: <suggestion> (stable ids)
```

Do not edit scoped files while the review runs. Wait for the notice; do not poll. Start one reviewer, or two in round 1 of [Loop](#loop) when the user names two models. Timeout, error, or no reply is not approval. Check each finding yourself, then report.

Any other change, review in this session. A reviewer never starts a reviewer.

## Workflow

1. Determine the review scope from the user request, PR, current branch, or relevant changed files. See [Scope](#scope).
2. Gather the diff and any file/context excerpts needed to evaluate the change without guessing, plus the original requirements and the project instructions.
3. Review the change, following each reference file in turn:
   - [`references/bugs.md`](references/bugs.md): bugs, breakages, security, devex regressions, feature-flag leaks, and other branch-audit risks.
   - [`references/instructions.md`](references/instructions.md): compliance with the project's `AGENTS.md` and `CLAUDE.md`, code-quality rules included.
   - [`references/tests.md`](references/tests.md): whether each test the change touches, or that covers the behavior it changes, has a real oracle, can go red, and repeats no other test.
   - When the change touches UI, every installed skill that reviews interface design (layout, typography, color, accessibility, motion), applied to the UI part of the change.
4. Record findings with file references and evidence, grouped as Must fix, Should fix or Nice to have as defined under [Report](#report). Zero findings is an acceptable outcome.
5. Deduplicate the findings. When several findings are one class of bug, report it once and list every location, so the fix covers all of them.
6. [Validate](#validate) every finding.
7. [Report](#report).

The review changes no code and runs only read-only git and gh commands, except [Post to GitHub](#post-to-github) when the user asks for it. [Loop](#loop) is the one mode that edits.

## Scope

Review what the user names: uncommitted or staged changes, a branch, a PR link, or files. Nothing named: the uncommitted changes, or the last commit if there are none.

- **Staged:** `git diff --cached`
- **Uncommitted:** `git diff HEAD`, plus the untracked files from `git status --short`
- **A commit:** `git show <sha>`
- **A branch, or a diff against a base:** `git diff <base>...HEAD` (three-dot, so the comparison is against the merge-base)
- **A PR:** `gh pr diff <number>`, with `gh pr view <number>` for the description

Read the surrounding code at the revision under review. When that revision is checked out, read the files on disk. Otherwise stay on the current branch and read from the revision: `git show <ref>:<path>` and `git grep <pattern> <ref>`, after `git fetch origin pull/<number>/head` for a PR.

Confirm the diff is non-empty before reviewing, except in a tests audit.

### Tests audit

Runs when the user passes `tests` with the request, or asks in words to audit existing tests. A request to review a change is not one.

- **Scope:** the test files or suite the user names, else every test suite in the repository, plus the production code needed to see what they protect. No diff is needed; a clean tree is fine.
- **Workflow:** step 2 gathers the selected tests and that production code instead of a diff. Step 3 follows only [`references/tests.md`](references/tests.md). The other steps are unchanged.
- **Reviewer:** an audit runs in this session, even on tests this session wrote. It starts no reviewer.
- **Report:** after `What this change does:`, which here says what the tests cover, add `Scope:` with what was examined and what was not.

`tests` changes the scope only. The audit stays read-only, posts nothing, starts no subagents, and enters [Loop](#loop) only when the user also passes `loop`.

## Validate

Treat each finding as a hypothesis to confirm or refute, not an instruction to modify code.

- Every finding needs a concrete case: "this input or situation leads to this wrong result". No case, no finding.
- For a structure finding, the concrete case is the exact code and the named restructuring that removes it.
- Re-read the lines and confirm: the caller exists, the value can really be empty, the code really is unused.
- **Quote the specific code line:** file:line and verbatim text. For a missing field, quote its class definition; for a nullable value, its initialization; for a race, both sides.
- For framework-generated symbols, read and quote their generating metaclass, descriptor, ORM Meta block, migration, decorator or schema. Missing literal names in the class body or grep results do not prove absence.
- **If you cannot quote the motivating line(s), the finding is unverified.**
- When the project instructions name a source of truth the code must match, such as a spec, a pinned upstream release, or a contract, the finding must show how the code differs from it. Behavior that matches the source of truth, its bugs included, is refuted for this change; list it in one line as a follow-up.
- Validate the severity on its own, presuming neither that the reviewer is right nor that it exaggerates. Name the broken contract, the reachable case, and the consequence if shipped. Weigh likelihood and impact apart: a rare data loss or auth failure is still Must fix. A concern without that evidence, such as slowness with no measured workload, blocks nothing.
- Propose the root-cause fix with the least code. Prefer fixes that delete code. Never add layers, frameworks or config the problem does not need.
- No style taste, no "consider", no vague worries.

Validation is done when every finding is confirmed, refuted and dropped, or named under `Not checked`.

## Report

Very simple language: short sentences, everyday words. Explain a technical term the first time you use it. The reader may never have seen this code.

Start with `What this change does:` in two or three sentences.

Then the findings in three groups, skip empty groups:
- **Must fix:** bug, security, data loss, breaks at the expected load.
- **Should fix:** risky code without a test, real slowness, duplication, a function that mixes jobs, code that should not exist.
- **Nice to have:** small speed-ups, shorter forms.

Number findings across all groups, so the user can say "fix 2 and 5".
Every finding has all four parts, each one or two short sentences:

2. **Orders land on the wrong day** (`billing/close_day.py:L40-52`)
   - **What this is:** At midnight this job closes the day and bills all orders of that day.
   - **Problem:** It takes "today" from the server clock, which runs in UTC. An order placed
     at 00:30 in Berlin is billed on the day before.
   - **Fix:** Compute the day once in the shop's time zone:
     `datetime.now(ZoneInfo("Europe/Berlin")).date()`. One line, nothing else changes.
   - **If we skip it:** Late orders show the wrong date, and accounting fixes them by hand.

End with:
- `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`
- `Not checked:` one line, if something mattered and you could not check it.

Nothing found: `What this change does:`, then `Looks good. Ship.` and one line
on what you checked.

**Lead with what matters.** Order findings by leverage: correctness and security first, then structural regressions and missed simplifications, then everything else. Don't bury a real issue under cosmetic nits — a few high-conviction comments beat a long list.

- **Don't soften real issues.** "This might be a minor concern" when it's a bug that will hit production is dishonest.
- **Quantify problems when possible.** "This N+1 query will add ~50ms per item in the list" is better than "this could be slow."
- **Accept override gracefully.** If the author has full context and disagrees, defer to their judgment.

### Post to GitHub

Only when the user asks to post the review on the PR, and from the session, not the reviewer. After validation, post one review with a comment on the line of each finding:

```bash
gh api repos/<owner>/<repo>/pulls/<number>/reviews --input - <<'JSON'
<the review>
JSON
```

The review is JSON with `commit_id` (the PR's head SHA), `event` set to `COMMENT`, `body`, and `comments`, each with `path`, `line`, `side` set to `RIGHT`, and `body`. A `line` must be in the PR's diff, or GitHub rejects the whole review, so a finding outside the diff goes in the top-level `body`. A comment across several lines adds `start_line` and `start_side`.

- For small, self-contained fixes, include a committable suggestion block (a fenced `suggestion` block that replaces the commented lines).
- Never post a committable suggestion UNLESS committing the suggestion fixes the issue entirely.
- Only post ONE comment per unique issue.

## Loop

Runs when the user passes `loop` with the request: follow [`references/loop.md`](references/loop.md). Without it, the review is a single pass that ends at the report, and fixes only what the user asks for.
