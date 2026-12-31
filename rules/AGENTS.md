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

## T3 with `t3-pstack`
- Work directly by default. Run the full `poteto-mode` workflow only when the user requests it. UI, verification and review rules always apply.
- Follow named requests in plain language. Read skills such as Arena from the installed plugin's `skills/<name>/SKILL.md` and playbooks such as Babysit from `skills/poteto-mode/playbooks/<name>.md`. Use lowercase kebab-case names.
- Consult individual playbooks as references when useful. Reading one alone does not authorize delegation or publishing. When running Poteto, read each required skill before its step.
- For root-cause requests, use `principle-fix-root-causes` with the `investigation` playbook. Use `runtime-forensics` for live profiling or `trace-forensics` for captured traces. For diagnosis alone, report evidence without changing code.
- Before dispatching pstack agents, read `${XDG_CONFIG_HOME:-$HOME/.config}/t3-pstack/models.md` if the model sheet is absent from context. Use T3's `delegate_task` with the configured roles.
- For TypeScript tasks in `poteto-mode`, load `typescript-best-practices` before opening the first `.ts` or `.tsx` file.

## Code review
- In T3, review completed code after checks pass. Skip formatting and comments only when behavior is unchanged. Green CI is not review approval.
- Review the full change once. Then review only the diff since the last review, affected callers and open findings. Revisit earlier code if its assumptions changed. After a rebase, skip repeat review if the approved patch and its assumptions are unchanged.
- Use Thermos for broad or high-risk changes such as permissions, concurrency or data loss. Otherwise ask one fresh reviewer to find bugs, broken callers and unmet requirements.
- Wait for all reviewers before editing. Fix confirmed blockers together. Have one fresh reviewer check behavior changes after fixes or rebases. Repeat Thermos only for high-risk changes.
- For a single Poteto code review, choose the first eligible model in `interrogate reviewers` outside the parent thread's model family. If independent review is blocked, leave the change unapproved.
- If two fixes share an assumption and fail the same check, test that assumption before retrying.
- Count parallel reviews as one round. Stop on approval or after two rounds. For high-risk changes with unresolved blockers, reassess and allow up to three more rounds on those blockers. At the limit, report any blockers or unreviewed fixes and leave the change unapproved.

## Document review
- For new docs, full rewrites or changes to what readers must do, get one independent review from the reader's perspective. Skip wording tweaks.
- Request actionable fixes for errors, unclear steps, omissions and unnecessary text. Prefer cuts. Add only what readers need. Apply confirmed fixes once.

## Verification
- Run required checks and cover changed behavior and affected consumers. Leave full suites and matrices to CI unless requested. Report gaps.
- For performance fixes, link both local before-and-after measurements.

## Comments
- Use names, types, and structure to explain code we control. Reserve comments for legal notices, public API contracts, `// prettier-ignore`, and external constraints the code cannot express. Include issue or RFC links only for those constraints. When unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in a `// SAFETY:` comment.
- Check the rule before suppressing a diagnostic. Fix correctness and safety problems. Suppress only faulty, pedantic, or style-only rules.

## Subagents
- When asked to start a T3 coding thread without a model preference, use Sol 6.2 medium.
- Delegate independent work when it improves speed or quality.
- Keep long logs in files. Return the result, relevant failures and file paths so the parent can check the evidence without reloading the whole log.
- Agree on interfaces before parallel implementation. Keep one owner per shared file or interface.
- Keep pushes, deletions, and other destructive operations with the main agent.

## Replies
- Show old and new calls for public API changes. Link the work. Recommend and justify a choice for open decisions.
