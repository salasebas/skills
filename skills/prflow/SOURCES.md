# Sources

| Upstream | Commit |
| --- | --- |
| [t3dotgg/tstack: `skills/full-stop/SKILL.md`](https://github.com/t3dotgg/tstack/blob/main/skills/full-stop/SKILL.md) | `b4260d887cf2` |
| [t3dotgg/tstack: `skills/full-send/SKILL.md`](https://github.com/t3dotgg/tstack/blob/main/skills/full-send/SKILL.md) | `b4260d887cf2` |

## Ours

Keep these when you update.

- One skill with two explicit modes, `stop` and `send`. Changes common to both go once in Steps.
- `stop` never gets permission to merge.
- `send` asks before it merges changes to CI, authentication, permissions, payments, or migrations.
- Local steps: root-cause fix, `benchmark-checklist`, `blast-radius`, `deslop`, the `review-changes` loop, `file-pr`, and a recheck after a material rebase.
- Left out: the blanket permission to test without asking, and the model attribution.

## Check after an update

Try a call with no mode, a quoted command, `stop` with auto-merge on, `send` with failed checks, and `send` with a migration. Only a direct `send` with passing checks and any required approval may merge.

## License

t3dotgg/tstack: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Theo Browne.
