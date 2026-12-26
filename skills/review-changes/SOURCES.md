# Sources

| Upstream | Commit |
| --- | --- |
| [t3dotgg/tstack: `skills/sol-loop/SKILL.md`](https://github.com/t3dotgg/tstack/blob/main/skills/sol-loop/SKILL.md) | `b4260d887cf2` |
| [anthropics/claude-plugins-official: `plugins/code-review/commands/code-review.md`](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md) | `c905cd8fec34` |

## Ours

Keep these when you update.

- `references/loop.md` and `references/reviewer.md` adapt `sol-loop`. The bullets in `references/post-to-github.md` come from Anthropic's `/code-review`.
- A reviewer gets the brief verbatim, without the coordinator's instructions. Agents that reworded it dropped the read-only rule.
- The session reviews on its own unless it wrote the change. Delegating found the same defects for 2 to 4 times the cost.
- The brief is short. In two comparisons, long checklists found no extra bugs.
- The default reviewer is the strongest other model. Another family breaks ties.
- The first round can split independent behaviors. A second full review covers risky contracts and fixes that change assumptions elsewhere.
- Fixes go to the root cause. The loop stops when two rounds in a row find blockers caused by the last fixes.
- Project rules are read at the base revision, so a patch cannot waive its own checks.

## Ideas only

An earlier version used text from these. None of it is left, so check them for ideas and bring in only what fixes a failure you have seen.

| Upstream | Last checked |
| --- | --- |
| [cursor/plugins: `thermos/skills`](https://github.com/cursor/plugins/tree/main/thermos/skills) | `5102244dabd6` |
| [garrytan/gstack: `review/SKILL.md`](https://github.com/garrytan/gstack/blob/main/review/SKILL.md) | `5d647455f21e` |
| [DietrichGebert/ponytail: `skills/ponytail-review/SKILL.md`](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail-review/SKILL.md) | `2a1fe842d078` |
| [addyosmani/agent-skills: `skills/code-review-and-quality/SKILL.md`](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md) | `28f435ea69a7` |

The experiments behind these choices are in the [full history](https://github.com/salasebas/skills/blob/e18fe2a/skills/review-changes/SOURCES.md).

## License

- t3dotgg/tstack: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Theo Browne.
- anthropics/claude-plugins-official: [Apache-2.0](https://github.com/salasebas/skills/blob/main/LICENSES/Apache-2.0.txt).
