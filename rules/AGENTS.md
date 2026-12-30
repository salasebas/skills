---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write to the user in their language, progress updates included. Write code, docs, commits, issues, and PRs in English.
- Only turn recurring mistakes into lasting rules. Remove obsolete or redundant memories when updating them.
- Use GitHub CLI (`gh`) for GitHub operations. If it is unavailable, report the blocker.
- Publishing, messaging others, updating tickets, starting external jobs and merging require user authorization. Ask only for missing permission needed for the task.
- Use `rg` instead of `grep` and `fd` instead of `find`. Scope recursive searches to the relevant directories. Follow symlinks only when needed and after checking their targets.

## Research
- When designing public APIs, module boundaries or state ownership, add a check that exposes the main failure.
- Before relying on or ruling out a capability, check official docs and types for the installed version.
- Prefer existing dependencies unless a maintained library improves reliability or simplicity.
- For nontrivial designs or integrations with open design choices, compare two established projects. Cite their code and official docs. Explain what to adopt or reject and why.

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

## Code review
- In T3, run Thermos on completed code changes after checks pass. Skip one-line edits.
- Leave the code untouched until all reviewers finish. Fix confirmed blockers together, including regressions, unmet requirements and safety risks. Skip optional suggestions and unrelated issues.
- If fixes or a rebase change behavior, have one fresh reviewer check only those edits and affected callers.
- If two fixes share an assumption and fail the same check, test that assumption before trying another fix.
- Count parallel reviews as one round. If blockers remain after round three, reassess the approach. Use rounds four and five only to resolve and verify blockers.
- Stop as soon as reviewers approve the final behavior. After five rounds without approval, stop and report what still blocks the change.

## Document review
- For new docs, full rewrites or changes to what readers must do, ask one independent reviewer to read from the audience's perspective. Skip minor wording edits.
- Request only actionable fixes for factual errors, unclear steps, omissions and unnecessary text. Prefer cuts. Add only what readers need to finish the task. Apply confirmed fixes once.

## Verification
- Run required checks and cover changed behavior and affected consumers. Leave full suites and matrices to CI unless requested. Report gaps.
- For performance fixes, link both local before-and-after measurements.

## Comments
- Use names, types, and structure to explain code we control. Reserve comments for legal notices, public API contracts, `// prettier-ignore`, and external constraints the code cannot express. Include issue or RFC links only for those constraints. When unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in a `// SAFETY:` comment.
- Check the rule before suppressing a diagnostic. Fix correctness and safety problems. Suppress only faulty, pedantic, or style-only rules.

## Subagents
- Even when a playbook mandates Arena, use it only on user request or when a focused check leaves a material tradeoff. Compare only the disputed part.
- Delegate independent work when it improves speed or quality.
- Agree on interfaces before parallel implementation. Keep one owner per shared file or interface.
- Keep pushes, deletions, and other destructive operations with the main agent.

## Replies
- Show old and new calls for public API changes. Link the work. Recommend and justify a choice for open decisions.
