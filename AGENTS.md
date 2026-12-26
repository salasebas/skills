# AGENTS.md

This repository is one person's setup for coding agents. Read this file before you install, update, or change anything.

| Path | What it holds |
| --- | --- |
| `rules/AGENTS.md` | The global rules, installed to `~/.agents/AGENTS.md` |
| `skills/` | The skills kept here. `SOURCES.md` in a skill's folder credits what it copies |
| `README.md` | The list of skills, including those installed from other people's repos |

Run `python3 scripts/check_agent_docs.py` after a change. CI runs the same command.

## Install or update a machine

The same steps do both. Before you link or install, show each local rules file or skill that differs, ask whether to replace it or keep it, and skip what the user keeps. `npx skills` overwrites edited skills without asking.

1. Download the rules under another name. Claude Code loads any `AGENTS.md` it finds in a parent directory, including `/tmp`.

   ```bash
   curl -fsSL https://raw.githubusercontent.com/salasebas/skills/main/rules/AGENTS.md -o /tmp/agents-rules.md
   ```

2. If `~/.agents/AGENTS.md` differs, merge in the local rules the user keeps. Leave out rules for tools this machine lacks. Save the result to `~/.agents/AGENTS.md`.
3. Link the global rules file of each installed harness to `~/.agents/AGENTS.md`.
4. Install the skills kept here with `npx skills add salasebas/skills -g -s '*' -y`.
5. Install each skill under Always in the [README](https://github.com/salasebas/skills/blob/main/README.md#installed) with `npx skills add <link> -g -y`. Ask which other groups the user wants, except Per project, which installs inside a project. Use the links, because a repo can hold two skills with the same name.
6. Run `npx skills update -g`.
7. Compare `npx skills list -g` with the README. Report what is missing, what the README does not list, the local rules you kept, and each missing tool with what it blocks.

An error that says PromptScript does not support global installation is harmless.

## Change the skills

- List a skill from another repo under Installed in the README, linked to its folder on the default branch.
- When you copy or adapt someone else's skill into `skills/`, remove it from Installed and add a `SOURCES.md` to its folder. Follow the shape of [`skills/arena/SOURCES.md`](skills/arena/SOURCES.md): every upstream file or folder, the commit you copied, what is ours, and the license. Add a new MIT copyright line to `LICENSES/MIT.txt`.
- When you edit a skill that has a `SOURCES.md`, update its Ours list in the same change.

## Update a skill from its sources

When the user asks to update a skill that has a `SOURCES.md`:

1. For each upstream file or folder, compare the recorded commit with the default branch.
2. Tell the user what changed upstream, what you would bring in, and what conflicts with the Ours list. Wait for their choice.
3. Bring in only what they chose and keep everything under Ours.
4. Set the commit to the one you compared, once every change has a decision. Under Ours, note a change they rejected if it would come up again.
