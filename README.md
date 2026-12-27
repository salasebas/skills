# Skills

My setup for coding agents: global rules, the skills I keep, and the skills I install from other people.

## Install

The skills kept here:

```bash
npx skills add salasebas/skills -g -s '*'
```

Install `review-changes` with `test-design`. Include `no-comments` for loop mode.

```bash
npx skills add salasebas/skills -g -s review-changes test-design no-comments
```

The whole setup, with the rules and the other skills: ask your agent to set up `github.com/salasebas/skills`.

For T3 Code, ask for the [personal T3 setup](T3.md). Subsequent setup updates include the fork. The standard installation works without T3.

## Skills

- **[review-changes](./skills/review-changes/SKILL.md)**: Review a change for bugs, `AGENTS.md` compliance, and tests that catch nothing, and validate each finding.
- **[test-design](./skills/test-design/SKILL.md)** helps authors and reviewers choose tests, justify expected results, and preserve regression coverage.
- **[file-pr](./skills/file-pr/SKILL.md)**: Open a PR with a title that says why, and a body from `pr`.
- **[prflow](./skills/prflow/SKILL.md)** opens a PR. Use `$prflow stop` to leave it open or `$prflow send` to merge after checks and required approvals.
- **[implement](./skills/implement/SKILL.md)**, **[implement-spec](./skills/implement-spec/SKILL.md)**, **[spec-review](./skills/spec-review/SKILL.md)**: Matt Pocock's ticket flow, with his `code-review` renamed `spec-review`.
- **[python-development](./skills/python-development/SKILL.md)**: Python conventions: `uv`, type hints, PEP 723 scripts.
- **[typescript-development](./skills/typescript-development/SKILL.md)**: TypeScript conventions: strict mode, `pnpm`, `oxlint`, type modelling.
- **[rust-best-practices](./skills/rust-best-practices/SKILL.md)**: Rust rules: ownership, API design, errors, crates, docs, and tests.
- **[web-design-guidelines](./skills/web-design-guidelines/SKILL.md)**: Vercel's UI rules while you build, and a review when you ask for one.
- **[ui-diff](./skills/ui-diff/SKILL.md)** captures the running UI before and after a change and records interactions.
- **[human-writer](./skills/human-writer/SKILL.md)**: Rewrite text so it reads like a person wrote it. Run `/human-writer`.
- **[no-comments](./skills/no-comments/SKILL.md)**: Remove the comments from a diff and fix the code they excused. Run `/no-comments`.

### Other skills

The skills I install from other people, and the credits for the copies above: [`SOURCES.md`](./SOURCES.md).

## Rules

[`rules/AGENTS.md`](./rules/AGENTS.md) holds the rules every session loads. Setup installs it to `~/.agents/AGENTS.md` and links each harness to it.
