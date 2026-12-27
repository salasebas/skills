# AGENTS.md

This repository is one person's setup for coding agents.

| Path | What it holds |
| --- | --- |
| `rules/AGENTS.md` | The global rules, installed to `~/.agents/AGENTS.md` |
| `skills/` | The skills kept here |
| `SOURCES.md` | Everything from other people: the skills installed from their repos, and the credits for the copies in `skills/` |

Run `python3 scripts/check_agent_docs.py` from the repo root to check skills, required dependencies, and links locally. CI runs the same command.

## Set up or update a machine

Follow these steps when the user asks to install or update this setup. The same steps do both.

If the user requested the personal T3 plugin or the T3 marketplace already points to its local checkout, [prepare the plugin update](T3.md#prepare-the-update) first. Apply its skill selection to steps 2 and 3. Otherwise keep the standard setup.

1. Fetch the rules:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/salasebas/skills/main/rules/AGENTS.md -o /tmp/agents-rules.md
   ```

   The download is not named `AGENTS.md`, because Claude Code loads every `AGENTS.md` in a session's parent directories, so a copy in `/tmp` would reach every session started under it.

   If `~/.agents/AGENTS.md` exists and differs, show the user the differences and ask which local changes to keep. Merge those into the new file. Drop each rule that needs a tool this machine lacks, such as a CLI missing from `PATH`, a harness that is not installed, or `launchctl` off macOS, and drop a section left empty. Then copy the file to `~/.agents/AGENTS.md`.

   Find the harnesses installed on the machine and where each one reads its global rules, then symlink that file to `~/.agents/AGENTS.md`.

2. Install the skills kept here:

   ```bash
   npx skills add salasebas/skills -g -s '*' -y
   ```

3. Install the Always group. It contains dependencies of the skills kept here. Ask which other groups under Installed in [`SOURCES.md`](https://github.com/salasebas/skills/blob/main/SOURCES.md) the user wants, except Per project. For each link in the required and selected groups, run `npx skills add <link> -g -y`.

4. Refresh every installed skill to its source's latest version:

   ```bash
   npx skills update -g
   ```

   For the personal T3 setup, [install and verify the plugin](T3.md#install-and-verify) separately. The global skills updater does not update the plugin.

5. Compare the machine with the repo: `diff /tmp/agents-rules.md ~/.agents/AGENTS.md`, and `npx skills list -g` against `skills/` and `SOURCES.md`. An error saying PromptScript does not support global installation is harmless.

6. Report every difference to the user:
   - rules dropped for a missing tool, and local rules kept
   - skills from the repo that are not installed, and installed skills the repo does not list
   - each tool a rule or skill needs that the machine lacks, with what it blocks

## Change the skill lists

A skill from other people lives only under Installed in `SOURCES.md`, as the link to its folder on the source's default branch.

A skill kept here replaces an installed skill with the same name. When you keep a copy here, move its entry from Installed to Copied.

## Update a copied skill

To update a skill under Copied in `SOURCES.md`, read its upstream files on the default branch, bring in the new text, keep the changes its Changes column lists, and set Commit to the upstream commit you copied.

`review-changes` is assembled from several skills. To update it, follow [`skills/review-changes/SOURCES.md`](skills/review-changes/SOURCES.md).

For `prflow`, update both upstream workflows using [its source map](skills/prflow/SOURCES.md).
