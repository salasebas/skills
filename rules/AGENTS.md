---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write every message to the user, progress updates included, in the language they write their own messages in.
- Write code, comments, identifiers, internal docs, commits, issues, and PRs in English.
- Use GitHub CLI (`gh`) for GitHub operations. If it is unavailable, report the blocker.
- Use `rg` instead of `grep` and `fd` instead of `find`. Scope recursive searches to the relevant directories. Follow symlinks only when needed and after checking their targets.

## Research
- Check official docs and types for the installed version before relying on a capability or ruling it out.
- Prefer existing dependencies. Add a maintained library when it improves reliability or simplifies the solution.
- For integrations or nontrivial designs, compare how at least two established projects solve the same problem. Cite their sources and official docs. Explain what to keep, change, or reject for our constraints.

## Browser
- Use `agent-browser` for every browser task, over built-in browser automation and other browser tools, and to read a page that a web fetch could not. Use Aside only when the user asks for it.
- For a site behind a login, launch with `--state ~/.agent-browser/auth.json.enc`. When that login is missing or expired, ask the user to sign in to the site in Chrome, then run `agent-browser-import-logins`, which copies Chrome's logins there, encrypted, without the password manager's cookies.

## Dev servers
- In Claude Code on macOS, run ordinary dev servers as background tasks. Use `launchd` with absolute paths when a server must survive session exit or idle cleanup under critical memory pressure. Report how to stop the job with `launchctl remove <label>`.

## Code quality
- Fix the root cause. Limit changes to what correctness requires and the refactors the user requested.
- Prefer fewer branches, modes, and layers when behavior can stay the same.
- Put logic in the module that owns the concept and reuse the project's existing helpers. Keep feature checks out of shared paths, and add no special-case branches to flows the change is not about.
- Avoid pass-through wrappers and generic mechanisms that hide simple data.
- Make an unclear case explicit instead of covering it with a silent fallback or default.
- Split a file before a change takes it past about 1,000 lines, unless it is generated, data, or one unit that reads better whole; say which.

## Skills
- Before you write, change, or review code, load the skill for its language: `rust-best-practices`, `typescript-development`, `python-development`, or `golang-development`.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before you write or review documentation (READMEs, guides, RFCs), read and follow `~/.agents/skills/technical-writing/SKILL.md` and `~/.agents/skills/unslop/SKILL.md`.
- Before you create or edit a skill, `AGENTS.md`, or `CLAUDE.md`, load `writing-for-agents`.

### UI
- Before UI work, read the project's design guidance, including DESIGN.md and tokens. Follow its colors, typography, spacing, and component styles.
- For design, critique, audits, or polish, use the design skill the user or project selects. Default to `impeccable`. When using it on an existing UI without design guidance, offer `impeccable document`.
- Choose skills by what changes. A CSS edit in a React file alone needs no React skills.
- For visual changes, load `ui-diff` before editing to capture the baseline and verify the result. Use `web-design-guidelines` for new interfaces, accessibility changes, and UI audits.
- For CSS, Tailwind, or inline styles, use `good-css`. Add `better-ui` for surfaces or icons, `better-typography` for text styling, and `better-colors` for colors or tokens only when those change.
- Use `vercel-react-best-practices` for React or Next.js logic and rendering. Use `vercel-composition-patterns` when creating a React component or changing its props.
- For interaction or component behavior changes, use the relevant specialized skill. If none fits, use `emil-design-eng`.
- When you write or change an animation, load `animate`, plus `motion` when the project uses the Motion library.

## Review
- Treat a review finding from any source as a hypothesis: confirm it against the code before you present it or act on it.

## Verification
- Run checks for the changed behavior and affected consumers. Honor required project checks. Leave full suites and feature matrices to CI unless requested. Report gaps.

## Tests
- Before adding or extending a test, name the failure, the independent source of the expected result, and the gap in existing coverage. Extend the test that owns the case when possible.
- Choose the test that can expose the failure. Exercise a user flow end to end through its public entry point with real project dependencies. Fake only external services. Test a pure rule directly at its boundaries.
- Use property tests for invariants across many inputs. Use differential tests for compatibility. Compare against a trusted implementation or release only where behavior must stay the same.
- A useful test fails on the wrong behavior. Avoid assertions that repeat the implementation, echo mock inputs, or check trivial pass-throughs.
- Test each business rule where it lives. At other entry points, cover only their own responsibilities. Add a table row only for a distinct failure.
- Change a failing test only with evidence that its expectation is wrong or the requirement changed. Otherwise fix the code.
- Keep regression tests. If you merge or delete tests, drop assertions, or weaken them, first name the surviving assertion that catches the same failure.

## Comments
- Use names, types, and structure to explain code we control. Reserve comments for legal notices, public API contracts, `// prettier-ignore`, and external constraints the code cannot express. Include issue or RFC links only for those constraints. When unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in a `// SAFETY:` comment.
- Check the rule before suppressing a diagnostic. Fix correctness and safety problems. Suppress only faulty, pedantic, or style-only rules.

## Subagents
- Delegate independent work when it improves speed or quality.
- Give each subagent fresh context, a focused task, and a clear expected result.
- Unless the user or skill specifies otherwise, use Sol in Codex or Sonnet in Claude Code for straightforward research and retrieval. For other work, inherit the session model and effort.
- Keep changes to shared files or interfaces with one owner.
- Keep pushes, deletions, and other destructive operations with the main agent.

## Replies
- For completed fixes and features, explain what the user or issue needed and what changed for them. Show a short before-and-after example for public API changes.
- Link the work and report verification gaps. Recommend an option for open decisions and explain why.
- Include follow-ups only for confirmed issues or concrete next steps.
