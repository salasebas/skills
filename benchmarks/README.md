# Workflow benchmarks

Check whether a change to the rules, a skill or the review policy helps. The tasks and models stay the same, and only the instructions change.

Each run starts Claude Code or Codex in a fresh checkout. Your installed rules stay out, and the agent gets one prompt and the rules under test. Hidden checks then grade its change.

## Run it

You need `uv`, Bun, Rust, and both CLIs signed in. Install the [t3-pstack plugin](../T3.md) in Codex and keep its checkout at `~/Projects/t3-pstack`, or pass `--plugin`.

```sh
cd benchmarks
uv run run.py run --out /tmp/before                            # the rules in this checkout
uv run run.py run --out /tmp/after --rules ~/draft/AGENTS.md   # your draft
uv run run.py report /tmp/before
uv run run.py report /tmp/after
```

A run is 10 sessions, 5 cases with Astra and Opus. Expect 5 to 10 minutes with the current rules. For a close result, add `--repeat 3`, which reports medians. Repeat a command with the same `--out` to resume it.

| Option | Use |
| --- | --- |
| `--cases member-roles,csv-export` | Run only some cases |
| `--models opus` | Choose from [`models.toml`](models.toml) |
| `--mode poteto` | Start each prompt with Poteto Mode and `resolve` |
| `--arms current,thermos` | Compare the rules with a review policy from [`arms/`](arms) |
| `--skills DIR` | Test the skills in another folder. The default is [`skills/`](../skills) |

## Read the report

| Column | Meaning |
| --- | --- |
| No change | The agent never edited anything. The other columns leave these runs out |
| Expected route | Runs whose review matches `accept` in the case |
| Reviews done | Delegated reviewers that finished. A failed one never reviewed the change |
| Core | Hidden checks that the request states |
| Deep | Hidden checks that a careful reader infers |
| All checks | Runs that pass every hidden check |
| Architecture | Answers from a blind judge, for the large case |
| Minutes, Tokens | Time and output tokens, with subagents included |

A change is better when it raises Deep or All checks at a cost you accept. A review that runs more often proves nothing alone.

## Cases

| Case | Language | Work | Expected review |
| --- | --- | --- | --- |
| [`refund-rounding`](cases/refund-rounding/prompt.md) | TypeScript | Small bug | None or one |
| [`private-imports`](cases/private-imports/prompt.md) | Rust | Real bug, [Web Doctor #42](https://github.com/salasebas/web-doctor/issues/42) | None or one |
| [`csv-export`](cases/csv-export/prompt.md) | TypeScript | Feature that asks for a review | One or Thermos |
| [`member-roles`](cases/member-roles/prompt.md) | TypeScript | Small permission change | One or Thermos |
| [`ledger-service`](cases/ledger-service/prompt.md) | TypeScript | New payments service | One or Thermos |

## Test only the reviewer

Give frozen patches with known defects to one reviewer, and compare the briefs in [`reviewers/`](reviewers) by defects found, time and false alarms. The read-only brief adapts [sol-loop](https://github.com/t3dotgg/tstack/blob/b4260d887cf22bd26617cdf86847138577d46414/skills/sol-loop/SKILL.md), under its [MIT license](../LICENSES/MIT.txt).

```sh
uv run run.py review --briefs read-only,open,thermos --repeat 3 --out /tmp/reviews
uv run run.py report /tmp/reviews
```

## Add a case

Create `cases/<name>/`. Any language works, because the checks are a command.

- `case.toml` has the expected review and the commands. Copy a similar case.
- `prompt.md` is all the agent sees.
- `seed/` holds the starting code. For a real issue, set `[source]` to a repository and the commit before its fix.
- The checks print one JSON line each, `{"name": "...", "tier": "core", "ok": true}`.
- `solution/` or `solution.patch` passes every check.

Run `uv run run.py verify` until it prints `ok`. It uses no model, and fails when the checks accept the starting code or reject the solution.

## Limits

- The agents work in a sandbox, but grading runs their tests on your machine without one.
- Claude Code keeps your home and sign-in and skips your settings, rules and skills. Codex gets a separate home.
- The sessions run outside T3. [`t3.md`](t3.md) and [`t3_stub.py`](t3_stub.py) stand in for its instructions and delegation tools, and the children they start are real. Confirm a surprising result in a T3 thread.
- Give the prompts to main sessions. A T3 subagent may not start subagents unless its task says so, so it skips the review.
- Agents solve most synthetic cases without a review. Only `private-imports` has separated the policies so far. Prefer real issues when you add cases.

See the [first results](results/2026-12-31.md).
