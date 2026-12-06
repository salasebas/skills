# Skills

My setup for coding agents: the global rules, the skills I keep, and the skills I install from other people.

## For agents: set up or update

Follow these steps when the user asks to install or update this setup. The same steps do both.

1. **Rules.** Fetch the current file:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/salasebas/skills/main/rules/AGENTS.md -o /tmp/AGENTS.md
   ```

   If `~/.agents/AGENTS.md` exists and differs, show the user the differences and ask which local changes to keep. Merge those into the new file, then copy it to `~/.agents/AGENTS.md`. Create the parent directories and any missing links in [Global rules](#global-rules). Preserve existing files and links. If a path points to different rules, report the conflict.

2. **Skills kept here.**

   ```bash
   npx skills add salasebas/skills -g -s '*' -y
   ```

3. **Skills from other people.** Ask which groups the user wants, then install every skill listed for those sources in [Skills installed from other people](#skills-installed-from-other-people) with `npx skills add <source> -g -s <skill> -s <skill> -y`.

   | Group | Sources |
   | --- | --- |
   | Always: skills here call `pr`, `tdd` and `babysit-pr` | `mattpocock/skills`, `t3dotgg/tstack` |
   | Frontend | `emilkowalski/skills`, `vercel-labs/agent-skills`, `vojtaholik/good-css`, `motiondivision/ai-kit`, `currents-dev/playwright-best-practices-skill`, `vercel-labs/agent-browser` |
   | Writing | `cursor/plugins` |
   | Everything else | `addyosmani/agent-skills`, `vercel-labs/skills` |

   Never pass `-s '*'` for `mattpocock/skills`. It would replace this repo's `implement` and `implement-spec`, and add a `code-review` that competes with `review-changes`.

4. **Update.** Run step 1, then:

   ```bash
   npx skills update -g
   ```

   It compares each skill's folder with the source repo, so it picks up fixes without a version bump.

5. **Antigravity skills.** After installing or updating skills, create `~/.gemini/config` if needed. If `~/.gemini/config/skills` is free, symlink it to `~/.agents/skills`. If the path already exists and Antigravity loads the shared skills there, keep it. Otherwise, preserve the path and add the absolute path to `~/.agents/skills` to the [global skills manifest](https://antigravity.google/docs/customization-discovery/#share-customizations-across-projects). Keep existing entries and add the shared path only once. If the manifest is unavailable or the shared skills still do not load, report the conflict.

6. **Check.** `npx skills list -g` shows the skills, and `cmp` on the file from step 1 and `~/.agents/AGENTS.md` is silent unless the user kept local changes. An error saying PromptScript does not support global installation is harmless.

   In `agy`, run `/skills` and look for `review-changes`. In the Antigravity App, open **Settings**, select the project, and look for the global `AGENTS.md` under **Customizations → Rules**.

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

These are not copied here. Install any of them with `npx skills add <source> -g -s <skill>`.

| Source | Skills |
| --- | --- |
| [`mattpocock/skills`](https://github.com/mattpocock/skills) | `ask-matt`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-me`, `grill-with-docs`, `grilling`, `handoff`, `improve-codebase-architecture`, `pr`, `research`, `retro`, `setup-matt-pocock-skills`, `tdd`, `teach`, `to-spec`, `to-tickets`, `triage`, `wait-what`, `wayfinder`, `writing-for-agents` |
| [`emilkowalski/skills`](https://github.com/emilkowalski/skills) | `animation-performance`, `animation-vocabulary`, `emil-design-eng`, `improve-animations`, `mobile-native`, `pick-ui-library`, `review-animations` |
| [`cursor/plugins`](https://github.com/cursor/plugins), `pstack` | `technical-writing`, `unslop` |
| `cursor/plugins`, `cursor-team-kit` | `deslop` |
| [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) | `vercel-composition-patterns`, `vercel-react-best-practices`, `web-design-guidelines` |
| [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) | `code-simplification` |
| [`vojtaholik/good-css`](https://github.com/vojtaholik/good-css) | `good-css` |
| [`motiondivision/ai-kit`](https://github.com/motiondivision/ai-kit) | `motion` |
| [`vercel-labs/agent-browser`](https://github.com/vercel-labs/agent-browser) | `agent-browser` |
| [`currents-dev/playwright-best-practices-skill`](https://github.com/currents-dev/playwright-best-practices-skill) | `playwright-best-practices` |
| [`vercel-labs/skills`](https://github.com/vercel-labs/skills) | `find-skills` |
| [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack) | `babysit-pr`, `council`, `modernize` |

For the two `cursor/plugins` rows the source is the folder URL, for example `https://github.com/cursor/plugins/tree/main/pstack`.

`animate-expo`, also from `emilkowalski/skills`, is installed per project in Expo projects: `npx skills add emilkowalski/skills -s animate-expo`.

[`sources.json`](./sources.json) records the folder hash of each copy I last installed, so a rename or removal upstream shows up. It is not a backup of the skill text.

## Links

Things I come back to. None of them is installed by this repo.

| Link | What it is |
| --- | --- |
| [`google-labs-code/design.md`](https://github.com/google-labs-code/design.md) | The `DESIGN.md` format: design tokens in YAML front matter, the reasoning in prose. `npx @google/design.md lint DESIGN.md` validates the file. |
| [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | `DESIGN.md` files modelled on the design systems of well-known brands, to copy and adjust. |
| [vercel.com/design.md](https://vercel.com/design.md) | Vercel's own `DESIGN.md`, as a worked example. |

## Licence

[MIT](./LICENSE). `review-changes` includes text from other MIT-licensed skills, named in its [`SOURCES.md`](./skills/review-changes/SOURCES.md). The skills in [`skills/THIRD_PARTY.md`](./skills/THIRD_PARTY.md) keep their own licence.
