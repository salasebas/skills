# Sources

| Upstream | Commit |
| --- | --- |
| [morganlinton/BeautifulRust: `skills/rust-best-practices/SKILL.md`](https://github.com/morganlinton/BeautifulRust/blob/main/skills/rust-best-practices/SKILL.md) | `b9718436d77e` |
| [morganlinton/BeautifulRust: `skills/rust-review/SKILL.md`](https://github.com/morganlinton/BeautifulRust/blob/main/skills/rust-review/SKILL.md) | `b9718436d77e` |

## Ours

Keep these when you update.

- The repo's conventions and design records win over the skill.
- Public APIs start from the caller and are checked from a downstream crate. `#[non_exhaustive]`, public fields, `Copy`, and auto traits count as promises.
- Own enums get exhaustive matches, checks return `Err` instead of `bool`, and unvalidated constructors say so in their name.
- A crate-wide error enum is allowed. `Default` is left out when no default is safe.
- `--all-features` applies only when features are additive. Verification covers the affected code and keeps `sccache` on.
- Concurrency, unsafe, and performance rules live in `references/`. `references/review.md` holds the checks from `rust-review`, and `review-changes` owns the report.
- Left out: Bevy, the evals, the comment rules, the final checklist, the lint files, and the test-first rules.

## License

morganlinton/BeautifulRust: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Morgan Linton.
