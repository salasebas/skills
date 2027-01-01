# Sources

| Upstream | Commit |
| --- | --- |
| [t3dotgg/tstack: `skills/sol-loop/SKILL.md`](https://github.com/t3dotgg/tstack/blob/main/skills/sol-loop/SKILL.md) | `b4260d887cf2` |

Adapted from upstream: the fixed brief with its repo, diff, intent and checks, the three severities and their meaning, the verdict line, verifying each finding before fixing it, reviewing only the fixes in later rounds, the limit of three rounds or five for risky changes, and stopping when fixes grow the change.

## Ours

Keep these when you update.

- The reviewer only reads. It runs no builds, tests, linters or programs, and the author reproduces its findings.
- The brief carries every requirement and asks for the inputs, orders and failures that the tests leave out.
- The reviewer comes from the t3-pstack model sheet. Upstream uses Sol unless the user names another model.
- A large change gets a second reviewer for structure. It uses the plugin's `thermo-nuclear-code-quality-review` skill by path and copies nothing from it.

## License

t3dotgg/tstack: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Theo Browne.
