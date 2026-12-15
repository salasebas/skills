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
- Build the smallest working version end to end, then add capabilities in working increments.
- Diagnose the root cause and fix it there, even when that takes a larger change.
- Limit changes to what correctness requires and the refactors the user requested.

## Research
- Check official docs and types for the installed version before relying on a capability or ruling it out.
- Prefer existing dependencies. Add a maintained library when it improves reliability or simplifies the solution.
- For integrations and nontrivial designs, study the official docs and established projects. Name the sources and explain what fits.

## UI
- Before UI work, read the project's `DESIGN.md` or similar design files (a design system, tokens, a style guide) when they exist, and take colors, typography, spacing and component styles from them. When the project has none, offer to write one with `impeccable document`.
- Show every UI change in screenshots of the running app, taken with `agent-browser` at 1440 and 390 pixels wide, in light and dark mode when the app has both. For a screen that already exists, take the before shots before you edit. For a change to an interaction or an animation, also record it with `agent-browser record`. Save the shots and recordings outside the repository, put them in your reply as Markdown images with absolute paths, and attach them to the PR with `gh`'s `--attach`.

## Browser
- Use `agent-browser` for every browser task, over built-in browser automation and other browser tools, and to read a page that a web fetch could not. Use Aside only when the user asks for it.
- For a site behind a login, launch with `--state ~/.agent-browser/auth.json.enc`. When that login is missing or expired, ask the user to sign in to the site in Chrome, then run `agent-browser-import-logins`, which copies Chrome's logins there, encrypted, without the password manager's cookies.

## Dev servers
- In Claude Code on macOS, start a process that must outlive your turn, such as a dev server, as a launchd job, because Claude Code kills the processes its Bash calls started (anthropics/claude-code#88071): `launchctl submit -l <label> -o <log> -e <log> -- /bin/sh -c "cd <dir> && exec <command>"`. Use absolute binary paths, because the job does not get your shell's `PATH`. Stop it with `launchctl remove <label>`.

## Code quality
- Prefer fewer branches, modes, and layers when behavior can stay the same.
- Put logic in the module that owns the concept and reuse the project's existing helpers. Keep feature checks out of shared paths, and add no special-case branches to flows the change is not about.
- Avoid pass-through wrappers and generic mechanisms that hide simple data.
- Make an unclear case explicit instead of covering it with a silent fallback or default.
- Split a file before a change takes it past about 1,000 lines, unless it is generated, data, or one unit that reads better whole; say which.

## Skills
- Before you write, change, or review code, load the skill for its language: `rust-best-practices`, `typescript-development`, `python-development`, or `golang-development`.
- Before you write or change UI, load `web-design-guidelines`, `good-css` for any styles (CSS files, Tailwind classes, inline styles), and `vercel-react-best-practices` for React or Next.js code.
- When you create a React component or change its props, load `vercel-composition-patterns`.
- To design a page or screen, or to critique, audit, or polish one, use `impeccable` unless the user or project selects a different design skill.
- When you style surfaces or icons (radius, shadows, optical alignment), load `better-ui`; for text, `better-typography`; for colors and tokens, `better-colors`.
- For interaction and component behavior details that no specialized skill covers, load `emil-design-eng`.
- When you write or change an animation, load `animate`, plus `motion` when the project uses the Motion library.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before you write or review documentation (READMEs, guides, RFCs), read and follow `~/.agents/skills/technical-writing/SKILL.md` and `~/.agents/skills/unslop/SKILL.md`.
- Before you create or edit a skill, `AGENTS.md`, or `CLAUDE.md`, load `writing-for-agents`.

## Review
- Treat a review finding from any source as a hypothesis: confirm it against the code before you present it or act on it.

## Verification
- Define what would prove the change works. Run the relevant tests, typecheck, build, or app and report gaps. Leave the full suite to CI unless requested.

## Tests
- Before adding a test, name the failure, the independent source of the expected result, and the gap in existing coverage. Extend the test that owns the case when possible.
- Choose the test that can expose the failure. Exercise a user flow end to end through its public entry point with real project dependencies. Fake only external services. Test a pure rule directly at its boundaries.
- Use property tests for invariants across many inputs. Use differential tests for compatibility. Compare against a trusted implementation or release only where behavior must stay the same.
- A useful test fails on the wrong behavior. Avoid assertions that repeat the implementation, echo mock inputs, or check trivial pass-throughs.
- Test each business rule where it lives. At other entry points, cover only their own responsibilities. Add a table row only for a distinct failure.
- Change a failing test only with evidence that its expectation is wrong or the requirement changed. Otherwise fix the code.
- Keep regression tests. Before merging or removing a test, name the test that still catches the same failure.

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
- Size each wave by independent questions or deliverables. Keep working while agents run.
- Give a worker only a piece that shares no files, interfaces, or state with other work in flight; changes that meet in one flow or data model have one owner.
- Start each subagent with fresh context (Codex: `fork_turns: "none"`) and a self-contained brief: objective, requirements, scope, constraints, expected output.
- Keep pushes, deletions, and other destructive operations on the main agent.
- Use the role defaults below unless the user specifies a model or effort. Other skills cannot override them. Use Persistent only on explicit request.
- In Codex, select the newest stable version of the requested family in the active provider's catalog. Pass its exact ID. Honor an explicit version. If the requested model or effort is unavailable, report it and ask before switching.
  - Fetcher, read-only, returns paths, quotes, or command output. Use `haiku` at `high` in Claude Code or Sol at `low` in Codex.
  - Scout, read-only, investigates a question and gives a judgment. Use `sonnet` at `high` in Claude Code. In Codex, use Sol at `medium`, or Astra at `medium` when the answer depends on several interacting systems.
  - Worker, implements an independent change. Use `opus` at `high` in Claude Code or Astra at `medium` in Codex.
    - In Codex, raise Astra to `high` for security fixes, subtle correctness risks, or changes spanning several systems. Reserve `xhigh` for architectural decisions with hard-to-reverse tradeoffs.
    - In Claude Code, raise it to `xhigh` for a security fix, a change where a subtle bug could pass review, or a task you expect to run over 30 minutes.
  - Reviewer or validator, read-only: the most capable model offered other than the session's, preferring another model family among comparable ones; with none, the session does it and says so; at `high`.

## Replies
- Answer briefly unless the user or skill asks for a specific format. Link the work and flag decisions that affect the user, tradeoffs, and anything you could not verify.
- For decisions left to the user, recommend an option and explain why.
- End substantive work with Follow-ups only when you found confirmed problems outside the task or have concrete next steps.
