# Third-party skills

These skills are copies of other people's work, kept here so they stay available. Their attribution lives in this file, not in the skill files.

| Skill | Copied from | Commit | Changes |
| --- | --- | --- | --- |
| `no-comments` | [`cursor/plugins`](https://github.com/cursor/plugins) | `e8d856f0273b`, `99559f2f5204` | pstack's `comment-sicko` agent moves to `references/comment-sicko.md` and a fresh-context subagent receives it. Calls to pstack's `how`, `why` and `architect` skills and its principle skills become plain instructions |
| `file-pr` | [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack) | `1085050f3bae` | The description paragraph and its examples become a pointer to the `pr` skill, the pointer to `leaving-pr-comments`, which is not installed, is gone, and the description records the alternatives ruled out |
| `full-send`, `full-stop` | [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack) | `1085050f3bae` | Full send's feedback step runs `review-changes` with `loop` where upstream runs `sol-loop`. Full stop no longer triggers on a closing "Full stop." used as emphasis. Full send asks before merging a high-risk change |
| `implement`, `implement-spec`, `spec-review` | [`mattpocock/skills`](https://github.com/mattpocock/skills) | `a496f5513d4a` | `code-review` is renamed `spec-review`, with a description that fires only from these two skills or for a check against a ticket or spec. `implement` drops the full test suite at the end, which runs in CI |
| `python-development` | [`sammcj/agentic-coding`](https://github.com/sammcj/agentic-coding) | `2f25cede7b08` | None |
| `rust-best-practices` | [`morganlinton/BeautifulRust`](https://github.com/morganlinton/BeautifulRust) | `b9718436d77e` | The repository's conventions and design records win over the skill. Bevy material, the evals, the comment rules (`rules/AGENTS.md` owns them), the final checklist, and the pointer to BeautifulRust's lint files are gone. `--all-features` applies only to additive features. A crate-wide error enum is allowed. `Default` is left out of choices that have no safe default. Concurrency, unsafe, and performance rules move to `references/`. `rust-review`'s checklist becomes `references/review.md`, without its report format, which `review-changes` owns |
| `typescript-development` | [`sammcj/agentic-coding`](https://github.com/sammcj/agentic-coding) | `2f25cede7b08` | Adds the `pnpm` line |
| `typescript-development`, the Types table and `references/patterns.md` | [`cursor/plugins`](https://github.com/cursor/plugins) | `23e4138daa01` | From pstack's `typescript-best-practices`, without its pointers to pstack's principle skills, which are not installed here |
| `golang-development` | [`sammcj/agentic-coding`](https://github.com/sammcj/agentic-coding) | `2f25cede7b08` | Drops the line that copies a golangci config from the author's machine |
| `web-design-guidelines` | [`vercel-labs/web-interface-guidelines`](https://github.com/vercel-labs/web-interface-guidelines) | `434b7f913646` | `SKILL.md` holds every rule of `AGENTS.md` in its order, plus each rule of `command.md` that `AGENTS.md` lacks under the matching heading. `command.md`'s Content & Copy rules go under Copy and apply only when the project follows them. `references/review.md` holds `command.md`'s review steps, anti-patterns, and output format |

Each copy's description is rewritten to say when to use the skill and what it does.

The copies from `sammcj/agentic-coding` are under Apache-2.0, and the rest under MIT. The licence texts are in [`LICENSES/Apache-2.0.txt`](../LICENSES/Apache-2.0.txt), [`LICENSES/MIT-pstack.txt`](../LICENSES/MIT-pstack.txt), [`LICENSES/MIT-beautifulrust.txt`](../LICENSES/MIT-beautifulrust.txt), and [`LICENSES/MIT-web-interface-guidelines.txt`](../LICENSES/MIT-web-interface-guidelines.txt).

`review-changes` is assembled from several skills. Its sources are in [`review-changes/SOURCES.md`](./review-changes/SOURCES.md).

The Comments section of [`rules/AGENTS.md`](../rules/AGENTS.md) is the list of allowed comments from pstack's Comment Sicko ([`comment-sicko.md`](./no-comments/references/comment-sicko.md)), without the persona or the review flow.
