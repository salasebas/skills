---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Reply and update in the user's language. Write code, docs, commits, issues, and PRs in English.
- Add rules only for recurring mistakes. Prune obsolete or redundant memories on update.
- Use `gh` for GitHub. Report if unavailable.
- Get approval before publishing, messaging others, updating tickets, starting external jobs, or merging.
- Use `rg`, not `grep`, and `fd`, not `find`. Scope recursive searches. Follow symlinks only when necessary, after checking targets.

## Research
- For public APIs, module boundaries, or state ownership, include a check exposing the main failure.
- Check official docs and types for the installed version before assuming or ruling out capabilities.
- Prefer existing dependencies. Add maintained libraries for reliability or simplicity.
- For integrations or nontrivial designs, compare solutions from 2+ established projects. Cite sources and official docs. Justify what fits, needs adapting, or doesn't.

## Browser
- Use `aside-browser` via `aside repl` for browsing, signed-in services, and source verification.
- For multi-source research, use `aside exec --model openai-codex/gpt-6.3-astra` only with a connected ChatGPT model. Otherwise or on failure, use `aside repl`. Never use Aside's default model.
- Use `agent-browser` for development, debugging, and UI testing.

## Dev servers
In Claude Code on macOS, background dev servers. To survive session exit or memory-pressure cleanup, use `launchd` with absolute paths and share `launchctl remove <label>`.

## Code
- Stay on task. Fix root causes in the owning module. Reuse helpers, keep feature logic local, and fail explicitly.
- Split before ~1,000 lines. Justify exceptions for generated files, data, or cohesive units.
- Prefer names, types, and structure. Comment only for legal notices, public API contracts, `// prettier-ignore`, or external constraints code can't express. Reserve issue and RFC links for those constraints. If unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in `// SAFETY:`.
- Check rules before suppressing diagnostics. Fix correctness and safety issues. Suppress only faulty, pedantic, or style-only rules.

## Skills
Before work, read applicable local skills directly from `~/.agents/skills/<name>/SKILL.md` and follow them.

- Writing or reviewing Rust → `rust-best-practices`. Python → `python-development`.
- Tests and coverage → `test-design`. Writing or editing Playwright tests → also `playwright-best-practices`.
- Creating or editing skills, `AGENTS.md`, or `CLAUDE.md` → `writing-for-agents`.

### UI
- First read and follow project design guidance, DESIGN.md, and tokens for color, typography, spacing, and component styles.
- Design, critique, audits, or polish → user or project choice, otherwise `impeccable`. With it, offer `impeccable document` for existing UIs lacking guidance.
- Visual changes → `ui-diff` before edits for baseline and verification.
- New interfaces, component behavior or accessibility changes, UI audits → `web-design-guidelines`.
- CSS, Tailwind, inline styles → `good-css`. Add by change: surfaces/icons → `better-ui`, text styling → `better-typography`, colors/tokens → `better-colors`.
- React or Next.js logic and rendering → `vercel-react-best-practices`. New React components or prop changes → `vercel-composition-patterns`.
- Build animations with `emil-design-eng`, review or fix with `improve-animations`. Add `motion` for Motion projects.

## Subagents
- Delegate independent work when it improves speed or quality.
- Agree on interfaces before parallel implementation. Assign one owner per shared file or interface.
- Only the main agent pushes, deletes, or performs other destructive operations.

## Review and verification
- In T3, run Thermos before opening PRs or reporting code done, except for docs or one-line edits.
- Fix only code-confirmed findings. Have a fresh reviewer verify fixes. Report leftovers after two rounds.
- Run required checks. Cover changed behavior and affected consumers. Leave full suites and matrices to CI unless requested. Report gaps.

## Replies
- Link the work. Recommend and justify a choice for open decisions.
- For public API changes, show old and new calls. For performance fixes, link local measurements before and after.
