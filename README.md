# Skills

My setup for coding agents: global rules, the skills I keep, and the skills I install from other people.

## Install

The skills kept here:

```bash
npx skills add salasebas/skills -g -s '*'
```

One skill:

```bash
npx skills add salasebas/skills -g -s review-changes
```

The whole setup, with the rules and the other skills: ask your agent to set up `github.com/salasebas/skills`.

## Skills

- **[review-changes](./skills/review-changes/SKILL.md)**: Review a change for bugs, `AGENTS.md` compliance, and tests that catch nothing, and validate each finding.
- **[file-pr](./skills/file-pr/SKILL.md)**: Open a PR with a title that says why, and a body from `pr`.
- **[full-send](./skills/full-send/SKILL.md)**, **[full-stop](./skills/full-stop/SKILL.md)**: Say "full send" or "full stop" and the agent takes the change to a PR alone. Full send merges; full stop leaves the merge to you.
- **[implement](./skills/implement/SKILL.md)**, **[implement-spec](./skills/implement-spec/SKILL.md)**, **[spec-review](./skills/spec-review/SKILL.md)**: Matt Pocock's ticket flow, with his `code-review` renamed `spec-review`.
- **[python-development](./skills/python-development/SKILL.md)**: Python conventions: `uv`, type hints, PEP 723 scripts.
- **[typescript-development](./skills/typescript-development/SKILL.md)**: TypeScript conventions: strict mode, `pnpm`, `oxlint`, type modelling.
- **[rust-best-practices](./skills/rust-best-practices/SKILL.md)**: Rust rules: ownership, API design, errors, crates, docs, and tests.
- **[golang-development](./skills/golang-development/SKILL.md)**: Go conventions and testing.
- **[web-design-guidelines](./skills/web-design-guidelines/SKILL.md)**: Vercel's UI rules while you build, and a review when you ask for one.
- **[human-writer](./skills/human-writer/SKILL.md)**: Rewrite text so it reads like a person wrote it. Run `/human-writer`.
- **[no-comments](./skills/no-comments/SKILL.md)**: Remove the comments from a diff and fix the code they excused. Run `/no-comments`.

### Other skills

The skills I install from other people, and the credits for the copies above: [`SOURCES.md`](./SOURCES.md).

## Rules

[`rules/AGENTS.md`](./rules/AGENTS.md) holds the rules every session loads. Setup installs it to `~/.agents/AGENTS.md` and links each harness to it.

## Links

Things I come back to. None of them is installed by this repo.

| Link | What it is |
| --- | --- |
| [`google-labs-code/design.md`](https://github.com/google-labs-code/design.md) | The `DESIGN.md` format: design tokens in YAML front matter, the reasoning in prose. `npx @google/design.md lint DESIGN.md` validates the file. |
| [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | `DESIGN.md` files modelled on the design systems of well-known brands, to copy and adjust. |
| [vercel.com/design.md](https://vercel.com/design.md) | Vercel's own `DESIGN.md`, as a worked example. |
