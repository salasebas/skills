# Sources

| Upstream | Commit |
| --- | --- |
| [morganlinton/BeautifulRust: `skills/rust-best-practices/SKILL.md`](https://github.com/morganlinton/BeautifulRust/blob/main/skills/rust-best-practices/SKILL.md) | `b9718436d77e` |
| [morganlinton/BeautifulRust: `skills/rust-best-practices/references/`](https://github.com/morganlinton/BeautifulRust/tree/main/skills/rust-best-practices/references) | `b9718436d77e` |
| [morganlinton/BeautifulRust: `skills/rust-review/SKILL.md`](https://github.com/morganlinton/BeautifulRust/blob/main/skills/rust-review/SKILL.md) | `b9718436d77e` |

## Ours

Keep these when you update.

- The entry point holds shared rules and verification. Keep detailed guidance in `references/implementation.md`, `references/api.md` and `references/crates-docs-tests.md`. Preserve the triggers for each when merging upstream changes.
- Check `Send` on the returned future when required. Review unsafe invariants, lossy casts and trait consistency using concrete failure cases.
- The repo's conventions and design records win over the skill.
- Public APIs start from the caller and are checked from a downstream crate. `#[non_exhaustive]`, public fields, `Copy`, and auto traits count as promises.
- Own enums get exhaustive matches, checks return `Err` instead of `bool`, and unvalidated constructors say so in their name.
- A crate-wide error enum is allowed. `Default` is left out when no default is safe.
- `--all-features` applies only when features are additive. Verification covers the affected code, and compiling a benchmark is not measuring it.
- `references/` keeps five upstream digests unchanged. The concurrency, unsafe, and performance rules moved there from `SKILL.md`. `references/review.md` holds the checks from `rust-review`.
- Left out: Bevy, the evals, the comment rules, the final checklist, the lint files, and the test-first rules.

## License

morganlinton/BeautifulRust: [MIT](https://github.com/salasebas/skills/blob/main/LICENSES/MIT.txt), Copyright (c) 2026 Morgan Linton.
