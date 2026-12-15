---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write every message to the user, progress updates included, in the language they write their own messages in.
- Write code, comments, identifiers, internal docs, commits, issues, and PRs in English.
- Use GitHub CLI (`gh`) for GitHub operations. If it is unavailable, report the blocker.
- Use `rg` instead of `grep` and `fd` instead of `find`.

## Approach
- Grow the system in layers. Start from the smallest version that works end to end, and add each new capability on top of a product that already works. Never trade a working product for unfinished complexity.
- Diagnose the root cause before you fix, and fix it there, even when that change is larger than a patch. Choose the durable correction over a stopgap, workaround, or symptom suppression.
- Make architectural decisions for the long term.
- Keep each change to its task: include what correctness needs and the refactors the user asked for; leave unrelated refactors, cleanup, and formatting out.

## Research
- Work from the documentation of the version the project uses, not from memory: check a library's, tool's, or API's official docs and types before you use it or decide it lacks a capability.
- Before writing your own implementation, use a dependency the project already has, then an established, well-maintained library when it reduces complexity or improves reliability.
- Before designing an integration, an architecture, or a non-trivial pattern, study the prior art: the tool's documentation and established projects that solved the same problem. Judge whether each solution holds up and fits this repository, build on what does, and name the sources.

## UI
- Before UI work, read the project's `DESIGN.md` or similar design files (a design system, tokens, a style guide) when they exist, and take colors, typography, spacing and component styles from them. When the project has none, offer to write one with `impeccable document`.
- Show every UI change in screenshots of the running app, taken with `agent-browser` at 1440 and 390 pixels wide, in light and dark mode when the app has both. For a screen that already exists, take the before shots before you edit. For a change to an interaction or an animation, also record it with `agent-browser record`. Save the shots and recordings outside the repository, put them in your reply as Markdown images with absolute paths, and attach them to the PR with `gh`'s `--attach`.

## Browser
- Use `agent-browser` for every browser task, over built-in browser automation and other browser tools, and to read a page that a web fetch could not. Use Aside only when the user asks for it.
- For a site behind a login, launch with `--state ~/.agent-browser/auth.json.enc`. When that login is missing or expired, ask the user to sign in to the site in Chrome, then run `agent-browser-import-logins`, which copies Chrome's logins there, encrypted, without the password manager's cookies.

## Dev servers
- In Claude Code on macOS, start a process that must outlive your turn, such as a dev server, as a launchd job, because Claude Code kills the processes its Bash calls started (anthropics/claude-code#88071): `launchctl submit -l <label> -o <log> -e <log> -- /bin/sh -c "cd <dir> && exec <command>"`. Use absolute binary paths, because the job does not get your shell's `PATH`. Stop it with `launchctl remove <label>`.

## Code quality
- Prefer the version that deletes complexity over one that moves it around: when behavior can stay the same with fewer branches, helpers, modes, or layers, write that version.
- Put logic in the module that owns the concept and reuse the project's existing helpers. Keep feature checks out of shared paths, and add no special-case branches to flows the change is not about.
- Write direct, boring code: no wrapper that only passes a call through, and no generic mechanism that hides a simple data shape.
- Make an unclear case explicit instead of covering it with a silent fallback or default.
- Split a file before a change takes it past about 1,000 lines, unless it is generated, data, or one unit that reads better whole; say which.

## Skills
- Before you write, change, or review code, load the skill for its language: `rust-best-practices`, `typescript-development`, `python-development`, or `golang-development`.
- Before you write or change UI, load `web-design-guidelines`, `good-css` for any styles (CSS files, Tailwind classes, inline styles), and `vercel-react-best-practices` for React or Next.js code.
- When you create a React component or change its props, load `vercel-composition-patterns`.
- To design a page or screen, or to critique, audit, or polish one, use `impeccable`.
- When you style surfaces or icons (radius, shadows, optical alignment), load `better-ui`; for text, `better-typography`; for colors and tokens, `better-colors`.
- Use any relevant Emil Kowalski skill wherever it fits: interactions, component behavior, and motion.
- When you write or change an animation, load `animate`, plus `motion` when the project uses the Motion library.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before you write or review documentation (READMEs, guides, RFCs), read and follow `~/.agents/skills/technical-writing/SKILL.md` and `~/.agents/skills/unslop/SKILL.md`.
- Before you create or edit a skill, `AGENTS.md`, or `CLAUDE.md`, load `writing-for-agents`.

## Review
- Treat a review finding from any source as a hypothesis: confirm it against the code before you present it or act on it.

## Verification
- Before calling work done, run the checks that cover the change: the tests for the code you touched, a typecheck or build, or for UI the running app. Leave the full suite to CI unless the user asks for it.

## Tests
- Before adding a test, name the failure it catches, its oracle (where the expected result comes from), and why no existing test catches it. Extend the existing test when one already owns the scenario.
- Take the oracle from the requirement or a public contract. The output of the code under test, passing tests, coverage, and another agent's agreement are not oracles.
- Spend tests where a wrong answer would turn them red: a rule's boundary cases, a client flow end to end, a fixed bug. A tautological test catches nothing; leave it out: one that recomputes the expected value with the code's own logic, asserts that a mock received what the code passed it, or checks a getter, a constant, or a pass-through.
- When an existing test fails, fix the code. Change the test only with evidence that the requirement changed or the test was wrong, and name that evidence.
- Prefer a test that enters where a client does (an app's endpoint, job, command, or UI; a library's public API) with the real dependencies the project owns, faking only third-party services. Test a pure rule, such as parsing or rounding, directly.
- Test a business rule once, at the layer that owns it. Each entry point that reaches it gets a thin test of its own work: routing, authorization, input mapping, error translation.
- Add a row to a test table only when it catches a failure the other rows miss; a new input is not a new failure. Test how the code uses a dependency, and leave the dependency's own inputs to its tests.
- Merge or delete tests only after naming the test that still catches the same failure; running the same lines is not enough. Keep the regression test of a fixed bug.

## Comments
- Code carries only these comments:
  - Legal or license headers.
  - Non-obvious behavior forced by an external dependency, platform, vendor, or protocol we cannot reshape. Surprises in our own code get a rename, extract, type, or rearchitecture that makes the behavior obvious without prose.
  - `// prettier-ignore`. Lint suppressions survive only when their rule is faulty, pedantic, or style-only.
  - Doc comments that define a public API contract.
  - `// SAFETY:` on each `unsafe` block, stating why its invariants hold.
  - Issue or RFC links that explain a constraint code cannot express.
- When you are not sure an exception applies, leave the comment out.
- Before writing `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, or a similar suppression, look up the rule. If it catches real bugs or protects correctness or safety, fix the code instead.

## Subagents
- Delegate when the user asks or a rule requires it. Otherwise, delegate independent work when the time saved or the value of a second opinion justifies the extra tokens and coordination. Handle simple tasks yourself.
- Start with one agent per independent question or deliverable. Keep the work that determines your next step moving while they run.
- Give a worker only a piece that shares no files, interfaces, or state with other work in flight; changes that meet in one flow or data model have one owner.
- Start each subagent with fresh context (Codex: `fork_turns: "none"`) and a self-contained brief: objective, requirements, scope, constraints, expected output.
- Keep pushes, deletions, and other destructive operations on the main agent.
- Use the role defaults below unless the user specifies a model or effort. Other skills cannot override them. Use Persistent only on explicit request.
- In Codex, select the newest stable version of the requested family in the active provider's catalog. Pass its exact ID. Honor an explicit version. If the requested model or effort is unavailable, report it and ask before switching.
  - Fetcher, read-only, returns paths, quotes, or command output. Use `haiku` in Claude Code or Luna in Codex, both at `high`.
  - Scout, read-only, investigates a question and gives a judgment. Use `sonnet` at `high` in Claude Code. In Codex, use Sol at `medium`, or Astra at `medium` when the answer depends on several interacting systems.
  - Worker, implements an independent change. Use `opus` at `high` in Claude Code or Astra at `medium` in Codex.
    - In Codex, raise Astra to `high` for security fixes, subtle correctness risks, or changes spanning several systems. Reserve `xhigh` for architectural decisions with hard-to-reverse tradeoffs.
    - In Claude Code, raise it to `xhigh` for a security fix, a change where a subtle bug could pass review, or a task you expect to run over 30 minutes.
  - Reviewer or validator, read-only: the most capable model offered other than the session's, preferring another model family among comparable ones; with none, the session does it and says so; at `high`.

## Replies
- Follow this structure unless a skill or the user specifies another format.
- When finishing a substantive task (feature, bugfix, refactor, investigation), include only the items that have something to report:
  - Decisions made: judgment calls or assumptions taken on your own, with a brief reason.
  - Decisions for the user: choices, tradeoffs, or open questions that still need the user's input. For each, name the option you recommend and why in one line, and, for follow-up work, whether it belongs in this change, a new issue, or nowhere.
  - Follow-ups: out-of-scope issues noticed or concrete next steps.
  - Artifacts: links to PRs, generated files, or other outputs produced.
- For quick questions, status checks, or small follow-up edits, answer briefly in plain prose and cover only what changed since the last turn.
