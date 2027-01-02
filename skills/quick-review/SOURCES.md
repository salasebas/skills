# Sources

| Upstream | Commit |
| --- | --- |
| [t3dotgg/tstack: `skills/sol-loop/SKILL.md`](https://github.com/t3dotgg/tstack/blob/main/skills/sol-loop/SKILL.md) | `b4260d887cf2` |

Adapted from upstream: the fixed brief with its repo, diff, intent and checks, the three severity labels, verifying each finding before fixing it, reviewing only the fixes in later rounds, the limit of three rounds or five for risky changes, and stopping when fixes go too far.

## Ours

Keep these when you update.

- The reviewer only reads. It runs no builds, tests, linters or programs, and the author reproduces its findings.
- The brief carries every requirement and asks for the inputs, orders and failures that the tests leave out.
- Reviewers check explicit AGENTS.md rules on changed lines. Reviewers and authors use `test-design` for coverage decisions.
- The author weighs impact against added complexity regardless of severity labels. Rare but serious risks still block.
- An explicit reviewer choice wins. Otherwise prefer a different model family in t3-pstack’s reviewer list, then list order. Upstream defaults to Sol.
- Fixes go to the root cause with the least code. Upstream asks for the smallest change, which Lauren Tan [warned](https://x.com/poteto/status/2121646643124809848) leaves quick fixes that later agents copy.
- One reviewer covers correctness and maintainability unless the user requests a split. Use the plugin's structural criteria when available.
- Group findings by root cause without a verdict or quota. Leave nits alone unless they simplify a necessary fix.
- Repeat the selected mode after behavior changes or substantial restructuring. Compare against the reviewed state, including untracked files. Flag fixes left unreviewed at the round limit.

## License

t3dotgg/tstack: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Theo Browne.
