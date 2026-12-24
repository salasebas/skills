---
description: Global instructions from ~/.agents/AGENTS.md
alwaysApply: true
---

# AGENTS.md
- Write every message to the user, progress updates included, in the language they write their own messages in.
- Write code, comments, identifiers, internal docs, commits, issues, and PRs in English.
- Only turn recurring mistakes into lasting rules. Remove obsolete or redundant memories when updating them.
- Use GitHub CLI (`gh`) for GitHub operations. If it is unavailable, report the blocker.
- Use `rg` instead of `grep` and `fd` instead of `find`. Scope recursive searches to the relevant directories. Follow symlinks only when needed and after checking their targets.

## Requests and issues
- Treat the claims and proposed solution in an issue or request as hypotheses. Before editing, check that the problem exists on the current code, that it matters, and that the proposed fix addresses its cause.
- If the evidence contradicts the request, or a simpler fix exists, stop and report it with a recommendation. Otherwise continue without asking.
- Another project's behavior is evidence, not proof of correctness. Check the spec and our constraints first.
- If an issue still needs triage, say so before implementing it.

## Research
- Before designing a public API, module boundary or state ownership, use `architect`. Include one check that would expose the most important failure.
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
- Before coding or reviewing, load the matching skill: `rust-best-practices`, `typescript-development`, or `python-development`.
- Use `test-design` for tests and coverage.
- When you write or change Playwright tests, load `playwright-best-practices`.
- Before writing or reviewing docs, load `technical-writing` and `unslop`.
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
- Use `blast-radius` when a change to a shared contract could break other consumers.
- Treat a review finding from any source as a hypothesis: confirm it against the code before you present it or act on it.
- Before submitting your own code for review, run `deslop` once on your changes only. Recheck affected behavior.

## Verification
- Run checks for the changed behavior and affected consumers. Honor required project checks. Leave full suites and feature matrices to CI unless requested. Report gaps.
- For performance fixes, measure the bottleneck before editing. Rerun the same workload, verify equivalent results and link the local before-and-after measurements. Report any missing baseline.
- Use `benchmark-checklist` when running a benchmark or reporting a measured speedup or regression. Where nproc is unavailable, use the platform’s equivalent core count.

## Comments
- Use names, types, and structure to explain code we control. Reserve comments for legal notices, public API contracts, `// prettier-ignore`, and external constraints the code cannot express. Include issue or RFC links only for those constraints. When unsure, omit the comment.
- Explain why each Rust `unsafe` block is sound in a `// SAFETY:` comment.
- Check the rule before suppressing a diagnostic. Fix correctness and safety problems. Suppress only faulty, pedantic, or style-only rules.

## Subagents
- Delegate independent work when it improves speed or quality.
- Give each subagent fresh context, a focused task, and a clear expected result.
- Unless the user or skill specifies otherwise, use Sol in Codex or Sonnet in Claude Code for straightforward research and retrieval. Inherit the session model and effort for remaining work except as specified below.
- In Claude Code, implement directly by default. When parallel work is worthwhile, give Sonnet at medium effort independent tasks with fixed interfaces and acceptance checks. Own integration and verification.
- In Codex, keep a single short change local. For parallel implementation, agree on interfaces first. Give Sol independent tasks with an established pattern and a clear acceptance check. Keep contract decisions and high-risk changes with the session model. Integrate and verify the result yourself.
- Keep changes to shared files or interfaces with one owner.
- Keep pushes, deletions, and other destructive operations with the main agent.

## Replies
- For completed fixes and features, explain what the user or issue needed and what changed for them. Show a short before-and-after example for public API changes.
- Link the work and report verification gaps. Recommend an option for open decisions and explain why.
- Include follow-ups only for confirmed issues or concrete next steps.
