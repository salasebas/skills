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
- When built-in search and fetch cannot read the original source, open it with `aside-browser` instead of relying on secondhand reports.
- Use `agent-browser` for development, debugging, and UI testing.

## Dev servers
In Claude Code on macOS, background dev servers. To survive session exit or memory-pressure cleanup, use `launchd` with absolute paths and share `launchctl remove <label>`.

## Code quality
- Fix the root cause in its owning module. Reuse helpers, keep feature logic local, fail explicitly, and limit changes to the task.
- For new Python projects and standalone scripts, use `uv` and Python 3.14.
- Split files before they cross ~1,000 lines. Explain exceptions for generated files, data, or cohesive units.

## Skills
- For local skills, read `~/.agents/skills/<name>/SKILL.md` and follow it. The Skill tool refuses some skills.
- Before writing or reviewing Rust, load `rust-best-practices`.
- Use `test-design` for tests and coverage.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before you create or edit a skill, `AGENTS.md`, or `CLAUDE.md`, load `writing-for-agents`.

### UI
- Before UI work, read and follow the project's design guidance, including DESIGN.md and design tokens.
- For design, critique, audits, or polish, use the design skill chosen by the user or project. Default to `impeccable`. When using it on an existing UI without guidance, offer `impeccable document`.
- For visual changes, use `ui-diff` to capture existing states before editing and verify the result afterward.
- For new interfaces, changes to component behavior or accessibility, and UI audits, use `web-design-guidelines`.
- For CSS, Tailwind, or inline styles, use `good-css` and preserve the project's token format.
- Use `better-ui` to design or polish surfaces and icons, `better-typography` for font choices, type scales, text rendering, wrapping, truncation and numeric alignment, and `better-colors` for palettes, contrast and new tokens. Skip these three for routine token substitutions.
- For React or Next.js logic and rendering, use `vercel-react-best-practices`.
- Use `vercel-composition-patterns` when designing reusable React component APIs or refactoring composition.
- For animations, use `emil-design-eng` to build and `improve-animations` to review or fix.

## Claude Code with `t3-pstack`
- When `poteto-mode` is active, read and follow the plugin skills required for each step before starting it. Resolve `../<name>/SKILL.md` from the `poteto-mode` folder.
- For TypeScript tasks in `poteto-mode`, load `typescript-best-practices` before opening the first `.ts` or `.tsx` file.

## Review
- In T3, run Thermos on code changes when the requested work is done and checks pass. Skip review for docs and one-line edits.
- Leave the code untouched until every reviewer finishes. Then fix the findings you confirm in the code, all in one pass.
- If fixes or a rebase change behavior, have one fresh reviewer check only those edits and affected callers. Otherwise, stop.
- Count parallel reviews as one round. Allow up to three rounds total, or five for security, authentication, permissions, payments, data loss, or concurrency risks.
- Require reviewer approval of the final behavior. If rounds run out, stop and report what remains.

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
