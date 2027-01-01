# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""Compare two versions of the agent instructions on the same tasks. See README.md."""

import argparse
import contextlib
import fcntl
import json
import os
import re
import shutil
import signal
import statistics
import subprocess
import sys
import time
import tomllib
import uuid
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from agent import AGENT_HOMES, CACHE, ENVIRONMENT, HERE, HOME, MODELS, Session, Setup, write_json

CASES = HERE / "cases"
RUNS = CACHE / "workflow-bench" / "runs"
BASES = CACHE / "workflow-bench" / "bases"
CHECKOUTS = Path("/tmp").resolve() / "checkouts"
RUN_LIMIT = 60 * 60
# Agents often open several at once, as in `{resolve,quick-review}/SKILL.md`.
SKILL = re.compile(r"(?:([a-z0-9-]+)|\{([^{}]*)\})/SKILL\.md")


# --- Cases


def load_case(name: str) -> dict:
    return tomllib.loads((CASES / name / "case.toml").read_text())


def case_names(wanted: str) -> list[str]:
    known = sorted(path.parent.name for path in CASES.glob("*/case.toml"))
    names = known if wanted == "all" else wanted.split(",")
    if unknown := set(names) - set(known):
        raise SystemExit(f"Unknown cases: {', '.join(sorted(unknown))}. Known: {', '.join(known)}")
    return names


def git(cwd: Path, *arguments: str) -> str:
    identity = ["-c", "user.name=Bench", "-c", "user.email=bench@localhost", "-c", "commit.gpgsign=false"]
    return subprocess.run(["git", *identity, *arguments], cwd=cwd, check=True, capture_output=True, text=True).stdout


def shell(command: str, cwd: Path, *, online: bool = False) -> bool:
    env = ENVIRONMENT | ({"CARGO_NET_OFFLINE": "false"} if online else {})
    quiet = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    with subprocess.Popen(command, shell=True, cwd=cwd, env=env, start_new_session=True, **quiet) as process:
        try:
            return process.wait(timeout=900) == 0
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            return False


def copy_tree(source: Path, target: Path) -> None:
    """Clone on APFS, so a prepared build folder costs nothing."""
    target.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cp", "-Rc" if sys.platform == "darwin" else "-a", str(source), str(target)], check=True)


def touch(path: Path) -> None:
    """Cargo skips a file whose date is older than the last build."""
    for file in [path, *path.rglob("*")]:
        file.touch()


def fetch(repo: str, commit: str) -> Path:
    """Files of one upstream commit, without its history."""
    target = BASES / f"{Path(repo).name}-{commit[:12]}"
    if not target.exists():
        partial = target.with_suffix(".partial")
        shutil.rmtree(partial, ignore_errors=True)
        partial.mkdir(parents=True)
        git(partial, "init", "-q")
        git(partial, "fetch", "-q", "--depth", "1", repo, commit)
        git(partial, "checkout", "-q", "FETCH_HEAD")
        shutil.rmtree(partial / ".git")
        partial.rename(target)
    return target


def prepare(name: str) -> None:
    """Build the starting checkout once. Its history has one commit, so the real fix is not in it."""
    case, base, lock = load_case(name), BASES / name, BASES / f"{name}.lock"
    BASES.mkdir(parents=True, exist_ok=True)
    with lock.open("a") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        newest = max(path.stat().st_mtime for path in (CASES / name).rglob("*"))
        ready = base / ".git" / "ready"
        if ready.exists() and ready.stat().st_mtime > newest:
            return
        shutil.rmtree(base, ignore_errors=True)
        copy_tree(fetch(case["repo"], case["base"]) if "repo" in case else CASES / name / "seed", base)
        git(base, "init", "-q", "-b", "main")
        git(base, "add", "-A")
        git(base, "commit", "-q", "-m", "Initial commit")
        git(base, "update-ref", "refs/start", "HEAD")
        if "repo" in case:
            fetch(case["repo"], case["fix"])
        if "setup" in case and not shell(case["setup"], base, online=True):
            raise SystemExit(f"The setup of {name} failed in {base}")
        ready.touch()


def checkout(name: str) -> Path:
    target = CHECKOUTS / uuid.uuid4().hex[:8] / name
    copy_tree(BASES / name, target)
    return target


def grade(name: str, project: Path) -> dict[str, bool]:
    """Add the hidden tests to a copy and run each check there."""
    case = load_case(name)
    copy = project.with_name(f"{name}-graded")
    copy_tree(project, copy)
    if "repo" in case:
        fix = fetch(case["repo"], case["fix"])
        for path in case["tests"]:
            shutil.rmtree(copy / path, ignore_errors=True)
            (copy / path).unlink(missing_ok=True)
            copy_tree(fix / path, copy / path)
            touch(copy / path)
    else:
        shutil.copytree(CASES / name / "hidden", copy, dirs_exist_ok=True)
    results = {check: shell(command, copy) for check, command in case["checks"].items()}
    shutil.rmtree(copy, ignore_errors=True)
    return results


# --- Sessions


def build_setup(arguments: argparse.Namespace) -> Setup:
    """A copy of the rules, and the installed skills with the ones under test on top."""
    root = AGENT_HOMES / uuid.uuid4().hex[:8]
    rules, skills = root / "AGENTS.md", root / "skills"
    skills.mkdir(parents=True)
    rules.write_text(arguments.rules.read_text())
    ours = {skill.parent.name for skill in (HERE.parent / "skills").glob("*/SKILL.md")}
    tested = {skill.parent.name: skill.parent for skill in arguments.skills.glob("*/SKILL.md")}
    installed = {skill.parent.name: skill.parent for skill in (HOME / ".agents" / "skills").glob("*/SKILL.md")}
    for name, folder in ({name: folder for name, folder in installed.items() if name not in ours} | tested).items():
        (skills / name).symlink_to(folder.resolve())
    return Setup(str(rules), str(skills), str(arguments.plugin))


def finished_children(state: Path, deadline: float) -> list[Path]:
    """Finished children whose result the agent has not read. Blocks while any child is running."""
    while True:
        tasks = [path.parent for path in (state / "tasks").glob("*/task.json")]
        finished = [task for task in tasks if (task / "result.json").exists()]
        unread = [task for task in finished if not (task / "delivered").exists()]
        if unread or len(finished) == len(tasks):
            return unread
        if time.time() > deadline:
            raise TimeoutError("children still running")
        time.sleep(1)


def observe(state: Path) -> dict:
    """What the agent used: skills it opened, subagents it started and output tokens."""
    skills, subagents, spawned, tokens = set(), [], {}, 0
    setup = json.loads((state / "session.json").read_text())["setup"]
    known = {
        path.parent.name for root in (setup["skills"], f"{setup['plugin']}/skills") for path in Path(root).glob("*/SKILL.md")
    }
    for line in (state / "events.jsonl").read_text().splitlines():
        event = json.loads(line)
        item, message = event.get("item") or {}, event.get("message")
        calls = [item.get("command") or ""]
        blocks = message.get("content") if isinstance(message, dict) else None
        for block in blocks if isinstance(blocks, list) else []:
            if block.get("type") == "tool_use":
                calls.append(json.dumps(block["input"]))
                if block["name"] == "Skill":
                    skills.add(block["input"].get("skill", "").rpartition(":")[2])
                if block["name"] in {"Agent", "Task"}:
                    subagents.append(block["input"].get("description", "native"))
        skills.update(name for call in calls for one, many in SKILL.findall(call) for name in (one or many).split(","))
        tokens += sum(usage.get("outputTokens", 0) for usage in (event.get("modelUsage") or {}).values())
    for rollout in (state / "home" / ".codex" / "sessions").rglob("*.jsonl"):
        last = 0
        for line in rollout.read_text().splitlines():
            payload = json.loads(line).get("payload") or {}
            if payload.get("name") == "spawn_agent":
                spawned[payload["call_id"]] = json.loads(payload["arguments"]).get("task_name", "native")
            if payload.get("type") == "token_count" and payload.get("info"):
                last = payload["info"]["total_token_usage"]["output_tokens"]
        tokens += last
    for path in sorted((state / "tasks").glob("*/task.json")):
        request, result = json.loads(path.read_text())["request"], json.loads((path.parent / "result.json").read_text())
        label = request.get("title") or request.get("role", "delegated")
        subagents.append(label if result["status"] == "completed" else f"{label} ({result['status']})")
        if (path.parent / "events.jsonl").exists():
            tokens += observe(path.parent)["tokens"]
    return {"skills": sorted(skills & known), "subagents": [*spawned.values(), *subagents], "tokens": tokens}


def clean_up(state: Path) -> None:
    for pid in state.glob("tasks/*/pid"):
        if not pid.with_name("result.json").exists():
            with contextlib.suppress(ProcessLookupError):
                os.killpg(int(pid.read_text()), signal.SIGTERM)
    for session in state.rglob("session.json"):
        for folder in (Path(json.loads(session.read_text())["cwd"]).parent, session.with_name("home").resolve()):
            if folder.parent in (CHECKOUTS, AGENT_HOMES):
                shutil.rmtree(folder, ignore_errors=True)


def run_case(name: str, model: str, setup: Setup, ask: str, state: Path) -> dict:
    target = MODELS[model]
    # Codex calls a skill with `$name` and Claude Code with `/name`.
    ask = re.sub(r"^\$", "/", ask) if target.provider == "claudeAgent" else ask
    prompt = f"{ask}\n\n{(CASES / name / 'prompt.md').read_text()}".lstrip()
    project = checkout(name)
    started = time.time()
    try:
        session = Session(target, setup, project, state, child=False)
        reply = session.turn(prompt)
        while children := finished_children(state, started + RUN_LIMIT):
            messages = []
            for child in children:
                (child / "delivered").touch()
                result = json.loads((child / "result.json").read_text())
                messages.append(f"Delegated task {child.name} {result['status']}.\n\n{result['summary']}")
            reply = session.turn("\n\n".join(messages))
        minutes = round((time.time() - started) / 60, 1)
        git(project, "add", "-A", "-N")
        patch = git(project, "diff", "refs/start")
        (state / "change.patch").write_text(patch)
        (state / "reply.md").write_text(reply)
        changed = sum(line[:1] in "+-" and line[:3] not in {"+++", "---"} for line in patch.splitlines() if line)
        checks = grade(name, project)
        return {"case": name, "model": model, "checks": checks, "minutes": minutes, "lines": changed, **observe(state)}
    finally:
        clean_up(state)


# --- Commands


def command_run(arguments: argparse.Namespace) -> None:
    root = RUNS / arguments.name
    if root.exists():
        raise SystemExit(f"{root} exists. Choose another name.")
    names = case_names(arguments.cases)
    print(f"{len(names) * arguments.repeat} sessions", flush=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(prepare, names))
    setup = build_setup(arguments)
    with ThreadPoolExecutor(arguments.jobs) as pool:
        jobs = {}
        for repetition in range(1, arguments.repeat + 1):
            for name in names:
                state = root / name / str(repetition)
                state.mkdir(parents=True)
                jobs[pool.submit(run_case, name, arguments.model, setup, arguments.ask, state)] = state
        try:
            for job in as_completed(jobs):
                if error := job.exception():
                    print(f"FAILED {jobs[job]}: {error!r}", flush=True)
                else:
                    write_json(jobs[job] / "result.json", job.result())
        except KeyboardInterrupt:
            pool.shutdown(wait=False, cancel_futures=True)
            raise
    shutil.rmtree(Path(setup.skills).parent, ignore_errors=True)
    report([arguments.name])
    if any(job.exception() for job in jobs):
        raise SystemExit(1)


def report(runs: list[str]) -> None:
    rows = defaultdict(list)
    for position, run in enumerate(runs):
        for path in (RUNS / run).glob("*/*/result.json"):
            result = json.loads(path.read_text())
            rows[result["case"], position].append(result)
    print(
        "\n| Case | Run | Checks passed | Minutes | Output tokens | Lines | Subagents |\n| --- | --- | --- | --- | --- | --- | --- |"
    )
    details = []
    for (case, position), results in sorted(rows.items()):

        def middle(field: str, results: list[dict] = results) -> float:
            return statistics.median(result[field] for result in results)

        passed = [sum(result["checks"].values()) for result in results]
        total = len(results[0]["checks"])
        subagents = statistics.median(len(result["subagents"]) for result in results)
        print(
            f"| {case} | {runs[position]} | {statistics.median(passed):g} of {total} | {middle('minutes'):g} "
            f"| {middle('tokens') / 1000:.0f}k | {middle('lines'):g} | {subagents:g} |"
        )
        missed = sorted({check for result in results for check, passed in result["checks"].items() if not passed})
        used = sorted({skill for result in results for skill in result["skills"]})
        started = [label for result in results for label in result["subagents"]]
        lines = [("missed", missed), ("skills", used), ("subagents", started)]
        details += [f"- {case}, {runs[position]}, {name}: {', '.join(values)}" for name, values in lines if values]
    failed = [path for run in runs for path in (RUNS / run).glob("*/*") if not (path / "result.json").exists()]
    print("\n" + "\n".join([*details, *(f"- FAILED and left out of the table: {path}" for path in failed)]))


def command_compare(arguments: argparse.Namespace) -> None:
    if missing := [name for name in arguments.names if not (RUNS / name).exists()]:
        raise SystemExit(f"No run named {', '.join(missing)} in {RUNS}")
    report(arguments.names)


def command_verify(arguments: argparse.Namespace) -> None:
    """Prove that the checks reject the starting code and accept the real solution. Uses no model."""

    def one(name: str) -> bool:
        case = load_case(name)
        prepare(name)
        before = checkout(name)
        after = checkout(name)
        if "repo" in case:
            fix = fetch(case["repo"], case["fix"])
            shutil.copytree(fix, after, dirs_exist_ok=True, copy_function=shutil.copyfile)
        else:
            shutil.copytree(CASES / name / "solution", after, dirs_exist_ok=True)
        start, solved = grade(name, before), grade(name, after)
        for project in (before, after):
            shutil.rmtree(project.parent, ignore_errors=True)
        good = not all(start.values()) and all(solved.values())
        print(f"{'ok' if good else 'BROKEN'} {name}, start {sum(start.values())}, solved {sum(solved.values())} of {len(solved)}")
        return good

    with ThreadPoolExecutor(4) as pool:
        if not all(list(pool.map(one, case_names(arguments.cases)))):
            raise SystemExit(1)


def main() -> None:
    def path(value: str) -> Path:
        return Path(value).expanduser().resolve()

    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    run = commands.add_parser("run", help="run every case once and save it under a name")
    run.set_defaults(handler=command_run)
    run.add_argument("name")
    run.add_argument("--rules", type=path, default=HERE.parent / "rules" / "AGENTS.md")
    run.add_argument("--skills", type=path, default=HERE.parent / "skills")
    run.add_argument("--plugin", type=path, default=HOME / "Projects/t3-pstack/plugins/pstack")
    run.add_argument("--ask", default="", help="text to put before each task, such as a skill to use")
    run.add_argument("--model", choices=MODELS, default="astra")
    run.add_argument("--repeat", type=int, default=1)
    run.add_argument("--jobs", type=int, default=4)
    run.add_argument("--cases", default="all")
    compare = commands.add_parser("compare", help="print saved runs side by side")
    compare.set_defaults(handler=command_compare)
    compare.add_argument("names", nargs="+")
    verify = commands.add_parser("verify", help="check the cases without a model")
    verify.set_defaults(handler=command_verify)
    verify.add_argument("--cases", default="all")
    arguments = parser.parse_args()
    arguments.handler(arguments)


if __name__ == "__main__":
    main()
