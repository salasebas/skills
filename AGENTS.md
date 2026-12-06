# AGENTS.md

This repository is one person's setup for coding agents.

| Path | What it holds |
| --- | --- |
| `rules/AGENTS.md` | The global rules, installed to `~/.agents/AGENTS.md` |
| `skills/` | The skills kept here. [`skills/THIRD_PARTY.md`](skills/THIRD_PARTY.md) lists the ones copied from other people |
| `SOURCES.md` | The skills installed from other people: one GitHub folder link per skill, in groups |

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

3. Ask which groups in [`SOURCES.md`](https://github.com/salasebas/skills/blob/main/SOURCES.md) the user wants, other than Per project. The Always group is required, because skills here call `pr`, `tdd`, and `babysit-pr`. For each link in those groups, run `pnpx skills add <link> -g -y`.

4. Refresh every installed skill to its source's latest version:

   ```bash
   pnpx skills update -g
   ```

5. Check: `pnpx skills list -g` shows the skills, and `cmp /tmp/AGENTS.md ~/.agents/AGENTS.md` is silent unless the user kept local changes. An error saying PromptScript does not support global installation is harmless.

## Change the skill lists

A skill from other people lives only in `SOURCES.md`, as the link to its folder on the source's default branch.

A skill kept here replaces an installed skill with the same name. When you keep a copy here, remove its link from `SOURCES.md` and add it to `skills/THIRD_PARTY.md`.

## Update a copied skill

To update a skill listed in `skills/THIRD_PARTY.md`, read its upstream files on the default branch, bring in the new text, keep the changes its Changes column lists, and set Commit to the upstream commit you copied.
