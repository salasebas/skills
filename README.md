# Skills

My setup for coding agents: global rules, the skills I keep, and the skills I install from other people.

## Install

Ask your agent:

> Read `AGENTS.md` in github.com/salasebas/skills and install this setup.

For T3 Code, ask for the [personal plugin](T3.md). This setup uses Thermos for reviews and skips `review-changes` and `prflow`. Future updates include the fork.

To install every skill kept here, including the two standalone workflows:

```bash
npx skills add salasebas/skills -g -s '*'
```

To install only `review-changes`, include `test-design`. Loop mode also needs `no-comments`.

```bash
npx skills add salasebas/skills -g -s review-changes test-design no-comments
```

## Update

> Read `AGENTS.md` in github.com/salasebas/skills and update this setup.

## My skills

- **[afk-care](./skills/afk-care/SKILL.md)** coordinates busy T3 chats while you are away.
- **[review-changes](./skills/review-changes/SKILL.md)** reviews a change for bugs, broken `AGENTS.md` rules, and tests that catch nothing, and validates each finding.
- **[interrogate](./skills/interrogate/SKILL.md)** has several models try to break a change or design. Run `/interrogate`.
- **[arena](./skills/arena/SKILL.md)** gives several models the same task and combines the best parts.
- **[test-design](./skills/test-design/SKILL.md)** helps choose tests, justify expected results, and keep regression coverage.
- **[file-pr](./skills/file-pr/SKILL.md)** opens a PR with a title that says why, and a body from `pr`.
- **[prflow](./skills/prflow/SKILL.md)** takes a change to a PR. Use `$prflow stop` to leave it open or `$prflow send` to merge after checks and required approvals.
- **[implement](./skills/implement/SKILL.md)**, **[implement-spec](./skills/implement-spec/SKILL.md)**, and **[spec-review](./skills/spec-review/SKILL.md)** are Matt Pocock's ticket flow, with his `code-review` renamed `spec-review`.
- **[python-development](./skills/python-development/SKILL.md)** covers `uv`, type hints, and PEP 723 scripts.
- **[typescript-development](./skills/typescript-development/SKILL.md)** covers strict mode, `pnpm`, `oxlint`, and type modelling.
- **[rust-best-practices](./skills/rust-best-practices/SKILL.md)** covers ownership, API design, errors, crates, docs, and tests.
- **[web-design-guidelines](./skills/web-design-guidelines/SKILL.md)** applies Vercel's UI rules while you build, and reviews when you ask.
- **[ui-diff](./skills/ui-diff/SKILL.md)** captures the running UI before and after a change and records interactions.
- **[human-writer](./skills/human-writer/SKILL.md)** rewrites text so it reads like a person wrote it. Run `/human-writer`.
- **[no-comments](./skills/no-comments/SKILL.md)** removes the comments from a diff and fixes the code they excused. Run `/no-comments`.
- **[show-me-your-work](./skills/show-me-your-work/SKILL.md)** logs decisions during long unattended work. Run `/show-me-your-work`.

Some of these adapt other people's skills. Each one credits them in its own `SOURCES.md`, with the commit it was copied from and what I changed. The license texts are in [`LICENSES/`](./LICENSES).

## Installed

These skills come from other people's repos. Install one with `npx skills add <link> -g`, using the link on its name.

### Always

My rules and skills depend on some of these.

| From | Skills |
| --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | [`ask-matt`](https://github.com/mattpocock/skills/tree/main/skills/engineering/ask-matt), [`codebase-design`](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design), [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs), [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling), [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me), [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs), [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), [`handoff`](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff), [`improve-codebase-architecture`](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture), [`pr`](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr), [`research`](https://github.com/mattpocock/skills/tree/main/skills/engineering/research), [`retro`](https://github.com/mattpocock/skills/tree/main/skills/engineering/retro), [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills), [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd), [`teach`](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach), [`to-spec`](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec), [`to-tickets`](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets), [`triage`](https://github.com/mattpocock/skills/tree/main/skills/engineering/triage), [`wait-what`](https://github.com/mattpocock/skills/tree/main/skills/productivity/wait-what), [`wayfinder`](https://github.com/mattpocock/skills/tree/main/skills/engineering/wayfinder), [`writing-for-agents`](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) |
| [t3dotgg/tstack](https://github.com/t3dotgg/tstack) | [`babysit-pr`](https://github.com/t3dotgg/tstack/tree/main/skills/babysit-pr), [`modernize`](https://github.com/t3dotgg/tstack/tree/main/skills/modernize) |

### Provided by t3-pstack

Use the [personal plugin](T3.md) for these skills in T3. Install the linked copies only for agents that lack the plugin.

| From | Skills |
| --- | --- |
| [cursor/plugins](https://github.com/cursor/plugins) | [`architect`](https://github.com/cursor/plugins/tree/main/pstack/skills/architect), [`benchmark-checklist`](https://github.com/cursor/plugins/tree/main/pstack/skills/benchmark-checklist), [`blast-radius`](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius), [`deslop`](https://github.com/cursor/plugins/tree/main/cursor-team-kit/skills/deslop), [`technical-writing`](https://github.com/cursor/plugins/tree/main/pstack/skills/technical-writing), [`unslop`](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) |

### Frontend

| From | Skills |
| --- | --- |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | [`agent-browser`](https://github.com/vercel-labs/agent-browser/tree/main/skills/agent-browser) |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | [`animate`](https://github.com/emilkowalski/skills/tree/main/skills/animate), [`animation-performance`](https://github.com/emilkowalski/skills/tree/main/skills/animation-performance), [`animation-vocabulary`](https://github.com/emilkowalski/skills/tree/main/skills/animation-vocabulary), [`break-ui`](https://github.com/emilkowalski/skills/tree/main/skills/break-ui), [`emil-design-eng`](https://github.com/emilkowalski/skills/tree/main/skills/emil-design-eng), [`fix-layout-shift`](https://github.com/emilkowalski/skills/tree/main/skills/fix-layout-shift), [`improve-animations`](https://github.com/emilkowalski/skills/tree/main/skills/improve-animations), [`interrupt-ui`](https://github.com/emilkowalski/skills/tree/main/skills/interrupt-ui), [`learn-taste`](https://github.com/emilkowalski/skills/tree/main/skills/learn-taste), [`mobile-native`](https://github.com/emilkowalski/skills/tree/main/skills/mobile-native), [`pick-ui-library`](https://github.com/emilkowalski/skills/tree/main/skills/pick-ui-library), [`prototype`](https://github.com/emilkowalski/skills/tree/main/skills/prototype), [`review-animations`](https://github.com/emilkowalski/skills/tree/main/skills/review-animations) |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | [`better-colors`](https://github.com/jakubkrehel/skills/tree/main/skills/better-colors), [`better-typography`](https://github.com/jakubkrehel/skills/tree/main/skills/better-typography), [`better-ui`](https://github.com/jakubkrehel/skills/tree/main/skills/better-ui) |
| [vojtaholik/good-css](https://github.com/vojtaholik/good-css) | [`good-css`](https://github.com/vojtaholik/good-css/tree/main/skills/good-css) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | [`impeccable`](https://github.com/pbakaus/impeccable/tree/main/.agents/skills/impeccable) |
| [motiondivision/ai-kit](https://github.com/motiondivision/ai-kit) | [`motion`](https://github.com/motiondivision/ai-kit/tree/main/plugins/motion/skills/motion) |
| [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) | [`playwright-best-practices`](https://github.com/currents-dev/playwright-best-practices-skill/tree/main/playwright-best-practices) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | [`vercel-composition-patterns`](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns), [`vercel-react-best-practices`](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) |

### Other

| From | Skills |
| --- | --- |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | [`code-simplification`](https://github.com/addyosmani/agent-skills/tree/main/skills/code-simplification) |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | [`find-skills`](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) |

### Per project

Install these inside the project, without `-g`.

- [`animate-expo`](https://github.com/emilkowalski/skills/tree/main/skills/animate-expo): Expo projects.
- [`design-taste-frontend`](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill): landing pages where you want Taste. It can activate on its own, so keep Impeccable as the default elsewhere.
- [`migrate-radix-to-base`](https://github.com/shadcn-ui/ui/tree/main/skills/migrate-radix-to-base): React projects on Radix UI.
- [`shadcn`](https://github.com/shadcn-ui/ui/tree/main/skills/shadcn): projects with a `components.json`.
- [`ui-sdk`](https://github.com/vercel-labs/ui/tree/main/packages/core/skills/ui-sdk): projects that use `@ui-sdk/*`.

## Rules

[`rules/AGENTS.md`](./rules/AGENTS.md) holds the rules every session loads. Setup installs it to `~/.agents/AGENTS.md` and links each harness to it.
