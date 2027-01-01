# AGENTS.md

This repository is one person's setup for coding agents. Read this file before you install, update, or change anything.

| Path | What it holds |
| --- | --- |
| `rules/AGENTS.md` | The global rules, installed to `~/.agents/AGENTS.md` |
| `skills/` | The skills kept here. `SOURCES.md` in a skill's folder credits what it copies |
| `benchmarks/` | Repeatable tasks that compare versions of the rules, the skills and the review policy |
| `README.md` | The list of skills, including those installed from other people's repos |

Run `python3 scripts/check_agent_docs.py` after a change. CI runs the same command.

## Install or update a machine

If the user requests the personal T3 plugin or the marketplace already uses its checkout, [prepare the fork](T3.md#prepare-the-update) first.

1. Download the rules under another name. Claude Code loads any `AGENTS.md` it finds in a parent directory, including `/tmp`.

   ```bash
   curl -fsSL https://raw.githubusercontent.com/salasebas/skills/main/rules/AGENTS.md -o /tmp/agents-rules.md
   ```

2. If `~/.agents/AGENTS.md` differs, show the local rules and merge in the ones the user keeps. Leave out rules for tools this machine lacks. Save the result to `~/.agents/AGENTS.md`.
3. Link the global rules file of each installed harness to `~/.agents/AGENTS.md`.
4. Install the skills kept here with `npx skills add salasebas/skills -g -s '*' -y`.
5. Install [Always](README.md#always) with `npx skills add <link> -g -y`. Use each folder link because a repo can contain several skills with the same name.
   - If Aside CLI is available, install or update its [bundled browser skill](README.md#aside). Otherwise report that interactive browsing needs Aside.
   - On first install, ask about Frontend and Other. On update, keep the user's selection.
   - Install [Matt's ticket workflow](README.md#ticket-workflow) only on request.
   - Install Per project skills only inside their projects.
6. Run `npx skills update -g`. If you prepared the fork, [install or update the plugin](T3.md#install-and-verify).
7. Compare `npx skills list -g` and the active plugin with the selected skills. Report missing or extra skills, local rules kept or dropped, and missing tools with what they block.

An error that says PromptScript does not support global installation is harmless.

## Change the skills

- List a skill from another repo under Installed in the README, linked to its folder on the default branch.
- When you copy or adapt someone else's skill into `skills/`, remove it from Installed and add a `SOURCES.md` to its folder. Follow the shape of [`skills/rust-best-practices/SOURCES.md`](skills/rust-best-practices/SOURCES.md): every upstream file or folder, the commit you copied, what is ours, and the license. Add a new MIT copyright line to `LICENSES/MIT.txt`.
- When you edit a skill that has a `SOURCES.md`, update its Ours list in the same change.

## Update a skill from its sources

When the user asks to update a skill that has a `SOURCES.md`:

1. For each upstream file or folder, compare the recorded commit with the default branch.
2. Tell the user what changed upstream, what you would bring in, and what conflicts with the Ours list. Wait for their choice.
3. Bring in only what they chose and keep everything under Ours.
4. Set the commit to the one you compared, once every change has a decision. Under Ours, note a change they rejected if it would come up again.
