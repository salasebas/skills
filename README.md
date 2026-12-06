# Skills

My setup for coding agents: the global rules, the skills I keep, and the skills I install from other people.

## Set up

Ask your agent to install or update this setup. It follows the steps in [`AGENTS.md`](./AGENTS.md).

## Skills kept here

| Skill | What it does |
| --- | --- |
| [`review-changes`](./skills/review-changes/SKILL.md) | Reviews a change for bugs, for compliance with your `AGENTS.md` and `CLAUDE.md`, and for tests that catch nothing or repeat other tests, and validates every finding before reporting it. `tests` audits existing test suites without a diff. `loop` has a reviewer subagent, on the most capable other model available, review in rounds while the session fixes. |
| [`file-pr`](./skills/file-pr/SKILL.md) | Opens a PR: checks for an existing one, a title that says why the change matters, the body from `pr`, and no drafts. From [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack). |
| [`full-send`](./skills/full-send/SKILL.md), [`full-stop`](./skills/full-stop/SKILL.md) | Say "full send" or "full stop" and the agent takes the change to a PR alone: proof, `review-changes` loop, `file-pr`, `babysit-pr`. Full send merges when the PR is ready; full stop leaves it for you. From [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack). |
| [`implement`](./skills/implement/SKILL.md), [`implement-spec`](./skills/implement-spec/SKILL.md), [`spec-review`](./skills/spec-review/SKILL.md) | Matt Pocock's ticket flow, kept here so it calls `spec-review`, his two-axis review (Standards and Spec) renamed from `code-review` so it doesn't run when you just ask for a review. From [`mattpocock/skills`](https://github.com/mattpocock/skills). |
| [`python-development`](./skills/python-development/SKILL.md) | Conventions for Python projects: `uv`, type hints, PEP 723 scripts. |
| [`typescript-development`](./skills/typescript-development/SKILL.md) | Conventions for TypeScript and JavaScript projects: strict mode, `pnpm`, `oxlint`, and rules for modelling types. |
| [`rust-best-practices`](./skills/rust-best-practices/SKILL.md) | Rules for writing Rust: ownership, API design, errors, crates, docs, and tests, with a review checklist and a digest of each source guide. The repository's own conventions win over it. From [`morganlinton/BeautifulRust`](https://github.com/morganlinton/BeautifulRust). |
| [`golang-development`](./skills/golang-development/SKILL.md) | Conventions for Go projects, with a testing reference. |
| [`web-design-guidelines`](./skills/web-design-guidelines/SKILL.md) | Vercel's web interface guidelines in one skill. The rules load while you build a UI, and the review steps load only when you ask for a review. Merges the guidelines' `AGENTS.md` and `command.md` from [`vercel-labs/web-interface-guidelines`](https://github.com/vercel-labs/web-interface-guidelines). |
| [`human-writer`](./skills/human-writer/SKILL.md) | Rewrites text, or writes it, so it reads like a person wrote it: short sentences in ASD-STE100 Simplified Technical English, with the same intent. Runs when you type `/human-writer`. |
| [`no-comments`](./skills/no-comments/SKILL.md) | Removes comments from a diff with a fresh-context subagent and fixes the code the comments were excusing. Runs when you type `/no-comments`. |

The language skills load only in a project that uses that language. The Python, TypeScript and Go skills are copies of sammcj's skills, and the TypeScript one adds pstack's type rules. The Rust skill is a trimmed copy of BeautifulRust's `rust-best-practices`; [`skills/THIRD_PARTY.md`](./skills/THIRD_PARTY.md) has the attribution.

`review-changes` is assembled from other review skills. [`SOURCES.md`](./skills/review-changes/SOURCES.md) records where each part came from, why the skill is shaped the way it is, and how to update it.

### Install

One skill, or all of them:

```bash
npx skills add salasebas/skills -g -s review-changes
```

```bash
npx skills add salasebas/skills -g -s '*'
```

## Global rules

[`rules/AGENTS.md`](./rules/AGENTS.md) holds the instructions every session loads. Each harness reads it from a different place:

| Harness | Where the file goes |
| --- | --- |
| Codex | `~/.codex/AGENTS.md`, a symlink to `~/.agents/AGENTS.md` |
| Grok | `~/.grok/AGENTS.md`, a symlink to `~/.agents/AGENTS.md` |
| Claude Code | `~/.claude/CLAUDE.md`, a symlink to `~/.agents/AGENTS.md` |
| Antigravity | `~/.gemini/AGENTS.md`, a symlink to `~/.agents/AGENTS.md` |
| Cursor | `~/.cursor/rules/agents.mdc`, a symlink to `~/.agents/AGENTS.md`. The frontmatter at the top of the file is for Cursor. |

The Comments section is the list of allowed comments from pstack's Comment Sicko ([`comment-sicko.md`](./skills/no-comments/references/comment-sicko.md)), without the persona or the review flow. It stops comments from being written; `/no-comments` removes the ones that got through.

## Skills installed from other people

These are not copied here. [`sources.json`](./sources.json) links each one to its folder on GitHub, in groups: `always`, `frontend`, `writing`, and `other`. Install one with `pnpx skills add <link> -g`.

`animate-expo`, also from `emilkowalski/skills`, is installed per project in Expo projects: `pnpx skills add emilkowalski/skills -s animate-expo`.

## Links

Things I come back to. None of them is installed by this repo.

| Link | What it is |
| --- | --- |
| [`google-labs-code/design.md`](https://github.com/google-labs-code/design.md) | The `DESIGN.md` format: design tokens in YAML front matter, the reasoning in prose. `npx @google/design.md lint DESIGN.md` validates the file. |
| [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | `DESIGN.md` files modelled on the design systems of well-known brands, to copy and adjust. |
| [vercel.com/design.md](https://vercel.com/design.md) | Vercel's own `DESIGN.md`, as a worked example. |

## Licence

[MIT](./LICENSE). `review-changes` includes text from other MIT-licensed skills, named in its [`SOURCES.md`](./skills/review-changes/SOURCES.md). The skills in [`skills/THIRD_PARTY.md`](./skills/THIRD_PARTY.md) keep their own licence.
