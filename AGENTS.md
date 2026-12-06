# AGENTS.md

This repository is one person's setup for coding agents.

| Path | What it holds |
| --- | --- |
| `rules/AGENTS.md` | The global rules, installed to `~/.agents/AGENTS.md` |
| `skills/` | The skills kept here. [`skills/THIRD_PARTY.md`](skills/THIRD_PARTY.md) lists the ones copied from other people |
| `sources.json` | The skills installed from other people: one GitHub folder link per skill, in groups |

## Set up or update a machine

Follow these steps when the user asks to install or update this setup. The same steps do both.

1. Fetch the rules:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/salasebas/skills/main/rules/AGENTS.md -o /tmp/AGENTS.md
   ```

   If `~/.agents/AGENTS.md` exists and differs, show the user the differences and ask which local changes to keep. Merge those into the new file, then copy it to `~/.agents/AGENTS.md`. Create the links in the README's [Global rules](README.md#global-rules) table that are missing.

2. Install the skills kept here:

   ```bash
   pnpx skills add salasebas/skills -g -s '*' -y
   ```

3. Ask which groups in [`sources.json`](https://raw.githubusercontent.com/salasebas/skills/main/sources.json) the user wants. Always include `always`: skills here call `pr`, `tdd`, and `babysit-pr`. For each link in those groups, run `pnpx skills add <link> -g -y`.

4. Refresh every installed skill to its source's latest version:

   ```bash
   pnpx skills update -g
   ```

5. Check: `pnpx skills list -g` shows the skills, and `cmp /tmp/AGENTS.md ~/.agents/AGENTS.md` is silent unless the user kept local changes. An error saying PromptScript does not support global installation is harmless.

## Change the skill lists

A skill from other people lives only in `sources.json`, as the link to its folder on the source's default branch. The README points there instead of listing them.

A skill kept here replaces an installed skill with the same name. When you keep a copy here, remove its link from `sources.json`.

## Update a copied skill

To update a skill listed in `skills/THIRD_PARTY.md`, read its upstream files on the default branch, bring in the new text, keep the changes its Changes column lists, and set Commit to the upstream commit you copied.

`web-design-guidelines` merges two files from [`vercel-labs/web-interface-guidelines`](https://github.com/vercel-labs/web-interface-guidelines):

- `SKILL.md` holds every rule of upstream `AGENTS.md`, in its order, plus each rule of upstream `command.md` that `AGENTS.md` lacks, under the matching heading. `command.md`'s Content & Copy rules go under Copy.
- `references/review.md` holds `command.md`'s review steps, anti-patterns, and output format.
