---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write to the user in their language, progress updates included. Write code, docs, commits, issues, and PRs in English.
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
- Use `aside-browser` via `aside repl` for everyday browsing and signed-in services.
- Use `agent-browser` for development, debugging, and UI testing.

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
- First read and follow project design guidance, DESIGN.md, and tokens for color, typography, spacing, and component styles.
- Design, critique, audits, or polish → user or project choice, otherwise `impeccable`. With it, offer `impeccable document` for existing UIs lacking guidance.
- Visual changes → `ui-diff` before edits for baseline and verification.
- New interfaces, component behavior or accessibility changes, UI audits → `web-design-guidelines`.
- CSS, Tailwind, inline styles → `good-css`. Add by change: surfaces/icons → `better-ui`, text styling → `better-typography`, colors/tokens → `better-colors`.
- React or Next.js logic and rendering → `vercel-react-best-practices`. New React components or prop changes → `vercel-composition-patterns`.
- Build animations with `emil-design-eng`, review or fix with `improve-animations`. Add `motion` for Motion projects.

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
