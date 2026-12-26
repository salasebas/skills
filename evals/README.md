# Agent evals

These evals replay mistakes that Claude Code made in real sessions. Each case runs `claude -p` on your subscription, in a copy of a small repo, with the rules, skills, and settings from this checkout.

## Run them

Run commands from the repo root, outside the Claude Code sandbox, because the runs need your Claude login.

```bash
python3 evals/run.py run --name before --ref main
python3 evals/run.py run --name after
python3 evals/run.py compare before after
```

`--ref` takes the rules, skills, and `evals/environment` from a Git ref that contains `evals/`. Without it, the run uses your working tree. Cases and checks always come from the working tree, so both runs face the same test.

| Option | Effect |
| --- | --- |
| `fix-issue-split sync-main` | Run only these cases |
| `--split dev holdout` | Choose groups of cases. The default is `commands dev` |
| `--runs 4` | Repeat each case. One run says little, because agents vary |
| `--jobs 10` | Run this many cases at the same time |
| `--regrade` | Grade the saved `--name` again without running agents |
| `--max-five-hour 0.9`, `--max-week 0.7` | Stop new runs once this share of your subscription limit is used |

Each run saves its transcripts, `results.json`, and `report.md` in `~/.cache/skills-evals/<name>/`. The score is the mean pass rate of all behaviors.

## Change what the agent gets

| To change | Edit |
| --- | --- |
| Global rules, installed as `CLAUDE.md` | `rules/AGENTS.md` |
| Skills | `skills/<name>/SKILL.md` |
| Text appended to the system prompt | `evals/environment/system-prompt.md` |
| Shell setup for Bash calls | `evals/environment/shell.zsh` |
| Permissions, sandbox, and hooks | `evals/environment/settings.json` |
| Model, effort, and unavailable tools | `evals/environment/environment.toml` |

`settings.json` and `shell.zsh` follow a private dotfiles repo, without the parts that no case needs. Copy a change there to use it in daily work. Skills that this repo does not contain come from `~/.agents/skills`, so a run on another machine can differ.

## Add a case

Create `evals/cases/<name>/` with these parts:

- `case.toml` holds the prompt, the group, and the checks. `evals/harness/checks.py` defines each kind of check.
- `repo/` is the project that the agent works in.
- `github/` holds the issues and pull requests that a stand-in for `gh` serves. No case contacts GitHub through `gh`.

`evals/cases/common.toml` adds checks to every case outside `commands`. Run the new case against `main` first, and confirm that it fails the way the real session did.

Use `dev` cases to improve the setup. Use `holdout` cases only to check a finished change, because tuning on them hides overfitting.

This repo is public. Keep every case synthetic.

## Replay private sessions

`evals/replay_history.py` turns real sessions into `replay` and `replay-holdout` cases. Each one asks the agent to write again a final message that you did not understand. They stay in `~/.cache/skills-evals/private-cases`.

## Trust the scores this far

- Most checks read commands, files, or pull requests, so they are exact.
- `plain-explanation` is a judgement by a model, decided by three votes. Against real replies, it ranked a confusing message above an accepted one about 70% of the time. Use it to compare versions, then read the messages.
- The cases leave out visual quality, Codex, browser tools, and the T3 Code tools and prompt.
