# Benchmarks

Find out whether a change to the rules or a skill helps. The same four tasks run with each version, and only the instructions change.

```sh
cd benchmarks
uv run run.py run before
uv run run.py run after --rules ~/draft/AGENTS.md
uv run run.py compare before after
```

Each run is 4 sessions and takes 5 to 10 minutes. You need `uv`, Bun, Rust, and Claude Code and Codex signed in. You also need the [t3-pstack plugin](../T3.md) in Codex and its checkout at `~/Projects/t3-pstack`, or pass `--plugin`.

| Option | Use |
| --- | --- |
| `--rules FILE` | Test another version of the rules. The default is this checkout |
| `--skills DIR` | Test the skills in another folder. The default is this checkout |
| `--ask TEXT` | Put text before each task, such as `'$quick-review when you finish'` or `'$t3-pstack:poteto-mode'` |
| `--model opus` | Use Opus or Sol. The default is Astra |
| `--cases NAME,NAME` | Run only some tasks |
| `--repeat 3` | Repeat and report medians. Use it when two versions come out close |

## Tasks

| Task | Language | Source |
| --- | --- | --- |
| `web-doctor-imports` | Rust | [Web Doctor #42](https://github.com/salasebas/web-doctor/issues/42) |
| `rust-url-paths` | Rust | [rust-url #1113](https://github.com/servo/rust-url/issues/1113) |
| `es-toolkit-throttle` | TypeScript | [es-toolkit #1611](https://github.com/toss/es-toolkit/issues/1611) |
| `payments-ledger` | TypeScript | A service built from a [written spec](cases/payments-ledger/prompt.md) |

The first three start from the commit before the real fix. The tests of that fix grade the result, and the agent never sees them.

## Read the result

Compare the checks passed first, then minutes and tokens. The list under the table shows the checks each version missed and the skills and subagents it used, so you can tell whether an instruction ran at all. An instruction that runs more often has not helped unless more checks pass.

## Add a task

Create `cases/<name>/` with the issue in `prompt.md` and this `case.toml`.

```toml
title = "What the task is"
repo = "https://github.com/owner/project"
base = "commit before the fix"
fix = "commit with the fix"
tests = ["test files to take from the fix"]
setup = "command that builds the project once"

[checks]
"what this proves" = "command that passes only when it works"
```

Then run `uv run run.py verify`. It uses no model, and it fails when the checks accept the starting code or reject the real fix.

## Limits

- The sessions run outside T3, with a stand-in for its delegation tools in [`t3_stub.py`](t3_stub.py). The subagents are real.
- Agents work in a sandbox. Grading runs their code without one.
