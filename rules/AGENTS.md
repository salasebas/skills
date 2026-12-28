---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write every message to the user, progress updates included, in the language they write their own messages in.
- Write code, comments, identifiers, internal docs, commits, issues, and PRs in English.
- Only turn recurring mistakes into lasting rules. Remove obsolete or redundant memories when updating them.
- Use GitHub CLI (`gh`) for GitHub operations. If it is unavailable, report the blocker.
- Get authorization before publishing, messaging others, updating tickets, starting external jobs or merging.
- Use `rg` instead of `grep` and `fd` instead of `find`. Scope recursive searches to the relevant directories. Follow symlinks only when needed and after checking their targets.

## Research
- When designing a public API, module boundary or state ownership, include a check that exposes the most important failure.
- Check official docs and types for the installed version before relying on a capability or ruling it out.
- Prefer existing dependencies. Add a maintained library when it improves reliability or simplifies the solution.
- For integrations or nontrivial designs, compare how at least two established projects solve the same problem. Cite their sources and official docs. Explain what to keep, change, or reject for our constraints.

## Browser
These rules override browser skills' default tool preferences.

- Start public research with web search and fetch.
- For everyday browsing and signed-in services, use `aside-browser` with `aside repl --host local --profile <work-id>`. If the work profile is missing or unclear, ask the user. Never use a personal profile.
- For development, debugging, and UI tests, use `agent-browser` in a fresh temporary session. Pass `--session <name> --idle-timeout 10m` on every command and close it when done.
- If a site requests sign-in or verification, stop recording, ask the user to complete it, and pause until they confirm. Never copy profiles, import logins, enable sync, or access password managers.

## Dev servers
- In Claude Code on macOS, run ordinary dev servers as background tasks. Use `launchd` with absolute paths when a server must survive session exit or idle cleanup under critical memory pressure. Report how to stop the job with `launchctl remove <label>`.

## Code quality
- Fix the root cause in its owning module. Reuse helpers, keep feature logic local, fail explicitly, and limit changes to the task.
- Split files before they cross ~1,000 lines. Explain exceptions for generated files, data, or cohesive units.

## Skills
- For local skills, read `~/.agents/skills/<name>/SKILL.md` and follow it. The Skill tool refuses some skills.
- Before writing or reviewing Rust or Python, load `rust-best-practices` or `python-development` respectively.
- Use `test-design` for tests and coverage.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before you create or edit a skill, `AGENTS.md`, or `CLAUDE.md`, load `writing-for-agents`.

### UI
- Before UI work, read the project's design guidance, including DESIGN.md and tokens. Follow its colors, typography, spacing, and component styles.
- For design, critique, audits, or polish, use the design skill the user or project selects. Default to `impeccable`. When using it on an existing UI without design guidance, offer `impeccable document`.
- Choose skills by what changes. A CSS edit in a React file alone needs no React skills.
- For visual changes, load `ui-diff` before editing to capture the baseline and verify the result. Use `web-design-guidelines` for new interfaces, accessibility changes, and UI audits.
- For CSS, Tailwind, or inline styles, use `good-css`. Add `better-ui` for surfaces or icons, `better-typography` for text styling, and `better-colors` for colors or tokens only when those change.
- Use `vercel-react-best-practices` for React or Next.js logic and rendering. Use `vercel-composition-patterns` when creating a React component or changing its props.
- For interaction or component behavior changes, use the relevant specialized skill. If none fits, use `emil-design-eng`.
- Use `emil-design-eng` to build animations and `improve-animations` to review or fix them. Also load `motion` when the project uses the Motion library.

## Review
- In T3, run Thermos before you open a PR or report a code change as done. Skip it for docs and one-line edits.
- Fix only the findings you confirm in the code, then have a fresh reviewer check the fixes. After two rounds, report what remains.

## Verification
- Run required checks and cover changed behavior and affected consumers. Leave full suites and matrices to CI unless requested. Report gaps.
- For performance fixes, link both local before-and-after measurements.

## Comments
- Use names, types, and structure to explain code we control. Reserve comments for legal notices, public API contracts, `// prettier-ignore`, and external constraints the code cannot express. Include issue or RFC links only for those constraints. When unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in a `// SAFETY:` comment.
- Check the rule before suppressing a diagnostic. Fix correctness and safety problems. Suppress only faulty, pedantic, or style-only rules.

## Subagents
- Delegate independent work when it improves speed or quality.
- Agree on interfaces before parallel implementation. Keep one owner per shared file or interface.
- Keep pushes, deletions, and other destructive operations with the main agent.

## Replies
- Show old and new calls for public API changes. Link the work. Recommend and justify a choice for open decisions.
