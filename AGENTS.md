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

   If `~/.agents/AGENTS.md` exists and differs, show the user the differences and ask which local changes to keep. Merge those into the new file. Drop each rule that needs a tool this machine lacks, such as a CLI missing from `PATH`, a harness that is not installed, or `launchctl` off macOS, and drop a section left empty. Then copy the file to `~/.agents/AGENTS.md`.

   Find the harnesses installed on the machine, and symlink each one's global rules file to `~/.agents/AGENTS.md`:

   | Harness | Global rules file |
   | --- | --- |
   | Claude Code | `~/.claude/CLAUDE.md` |
   | Codex | `~/.codex/AGENTS.md` |
   | Cursor | `~/.cursor/rules/agents.mdc`, which reads the frontmatter at the top of the file |
   | Antigravity | `~/.gemini/AGENTS.md` |
   | Grok | `~/.grok/AGENTS.md` |

   For a harness not in the table, find where it reads global rules in its documentation.

2. Install the skills kept here:

   ```bash
   pnpx skills add salasebas/skills -g -s '*' -y
   ```

3. Ask which groups in [`SOURCES.md`](https://github.com/salasebas/skills/blob/main/SOURCES.md) the user wants, other than Per project and Links. The Always group is required, because skills here call `pr`, `tdd`, and `babysit-pr`. For each link in those groups, run `pnpx skills add <link> -g -y`.

4. Refresh every installed skill to its source's latest version:

   ```bash
   pnpx skills update -g
   ```

5. Compare the machine with the repo: `diff /tmp/AGENTS.md ~/.agents/AGENTS.md`, and `pnpx skills list -g` against `skills/` and `SOURCES.md`. An error saying PromptScript does not support global installation is harmless.

6. Report every difference to the user:
   - rules dropped for a missing tool, and local rules kept
   - skills from the repo that are not installed, and installed skills the repo does not list
   - each tool a rule or skill needs that the machine lacks, with what it blocks

## Change the skill lists

A skill from other people lives only in `SOURCES.md`, as the link to its folder on the source's default branch.

A skill kept here replaces an installed skill with the same name. When you keep a copy here, remove its link from `SOURCES.md` and add it to `skills/THIRD_PARTY.md`.

## Update a copied skill

To update a skill listed in `skills/THIRD_PARTY.md`, read its upstream files on the default branch, bring in the new text, keep the changes its Changes column lists, and set Commit to the upstream commit you copied.

`review-changes` is assembled from several skills. To update it, follow [`skills/review-changes/SOURCES.md`](skills/review-changes/SOURCES.md).
