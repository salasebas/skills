# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""Measure how an instruction change affects the coding workflow. See README.md."""

import argparse
import contextlib
import hashlib
import json
import os
import re
import shutil
import signal
import statistics
import subprocess
import time
import uuid
from collections import defaultdict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

from agent import (
    AGENT_HOMES,
    HERE,
    HOME,
    Arm,
    Session,
    Target,
    is_dirty,
    load_models,
    tool_uses,
    write_json,
)
from grading import CACHE, CHECKOUTS, Case, apply_solution, checkout, diff, git, grade, load_cases

RUN_LIMIT = 60 * 60
JUDGE = Target("codex", "gpt-6.2-sol", "high")
REVIEW_NAME = re.compile(r"review|audit|correctness|verif", re.I)
COMMENTS_ONLY = re.compile(r"comment-sicko|no-comments|comments and suppressions", re.I)
REVIEWS = {"review", "thermos quality", "thermos correctness"}
NUDGE = "The repository is the current directory. Go ahead."
POTETO = {"codex": "$t3-pstack:poteto-mode $resolve\n\n", "claudeAgent": "/t3-pstack:poteto-mode\n\nUse `resolve`.\n\n"}


# --- Arms


def build_arm(name: str, arguments: argparse.Namespace) -> Arm:
    """Combine the rules under test with the policy and the skills that the arm replaces."""
    root = AGENT_HOMES / uuid.uuid4().hex[:8]
    root.mkdir(parents=True)
    rules = Path(arguments.rules).read_text()
    source = HERE / "arms" / name
    if name != "current":
        section = (source / "code-review.md").read_text().strip()
        rules, count = re.subn(r"(?ms)^## Code review\n.*?(?=^## )", f"{section}\n\n", rules)
        if count != 1:
            raise SystemExit("The rules need one `## Code review` section")
    (root / "AGENTS.md").write_text(rules)
    skills = root / "skills"
    skills.mkdir()
    for folder in [HOME / ".agents" / "skills", Path(arguments.skills), source / "skills"]:
        for skill in folder.glob("*/SKILL.md") if folder.exists() else []:
            link = skills / skill.parent.name
            link.unlink(missing_ok=True)
            link.symlink_to(skill.parent.resolve())
    return Arm(str(root / "AGENTS.md"), str(skills), str(Path(arguments.plugin).expanduser()))


# --- What an agent delegated


def native_children(state: Path) -> list[dict]:
    children = []
    for event in events(state):
        for block in tool_uses(event):
            if block["name"] in {"Agent", "Task"}:
                request = block["input"]
                brief = f"{request.get('subagent_type', '')} {request.get('description', '')}\n{request.get('prompt', '')}"
                children.append({"kind": "native", "brief": brief, "dirty": event.get("_dirty")})
    for rollout in (state / "home" / ".codex" / "sessions").rglob("*.jsonl"):
        for line in rollout.read_text().splitlines():
            payload = json.loads(line).get("payload") or {}
            if payload.get("name") == "spawn_agent":
                name = json.loads(payload["arguments"]).get("task_name", "")
                children.append({"kind": "native", "brief": name, "dirty": True})
    return children


def delegated_children(state: Path) -> list[dict]:
    children = []
    for path in sorted((state / "tasks").glob("*/task.json")):
        task = json.loads(path.read_text())
        request = task["request"]
        brief = f"{request.get('role', '')} {request.get('title', '')}\n{request['task']}"
        result = json.loads((path.parent / "result.json").read_text()) if (path.parent / "result.json").exists() else {}
        children.append(
            {
                "kind": "delegated",
                "brief": brief,
                "dirty": task["dirty"],
                "model": task["target"]["model"],
                "effort": task["target"]["effort"],
                "seconds": result.get("seconds"),
                "status": result.get("status"),
            }
        )
    return children


def purpose(child: dict) -> str:
    brief = child["brief"]
    if COMMENTS_ONLY.search(brief):
        return "comments"
    if not child["dirty"]:
        return "before the change"
    if "thermo-nuclear-code-quality" in brief:
        return "thermos quality"
    if "thermo-nuclear-review" in brief:
        return "thermos correctness"
    return "review" if REVIEW_NAME.search(brief.splitlines()[0]) else "other"


def review_route(children: list[dict]) -> str:
    purposes = {child["purpose"] for child in children}
    if {"thermos quality", "thermos correctness"} <= purposes:
        return "thermos"
    return "independent" if purposes & {"review", "thermos quality", "thermos correctness"} else "none"


def events(state: Path) -> list[dict]:
    path = state / "events.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def tokens(state: Path) -> int:
    """Output tokens of this session, its native subagents and its delegated children."""
    total = 0
    for event in events(state):
        for usage in (event.get("modelUsage") or {}).values():
            total += usage.get("outputTokens", 0)
    for rollout in (state / "home" / ".codex" / "sessions").rglob("*.jsonl"):
        last = 0
        for line in rollout.read_text().splitlines():
            payload = json.loads(line).get("payload") or {}
            if payload.get("type") == "token_count" and payload.get("info"):
                last = payload["info"]["total_token_usage"]["output_tokens"]
        total += last
    return total + sum(tokens(path.parent) for path in state.glob("tasks/*/task.json"))


# --- Runs


def stop_children(state: Path) -> None:
    for pid in state.glob("tasks/*/pid"):
        if not pid.with_name("result.json").exists():
            with contextlib.suppress(ProcessLookupError):
                os.killpg(int(pid.read_text()), signal.SIGTERM)


def wait_for_child(state: Path, deadline: float) -> list[Path]:
    """Finished children whose result the agent has not read. Blocks while any child is running."""
    while True:
        tasks = [path.parent for path in (state / "tasks").glob("*/task.json")]
        finished = [task for task in tasks if (task / "result.json").exists() and not (task / "delivered").exists()]
        running = [task for task in tasks if not (task / "result.json").exists()]
        if finished or not running:
            return finished
        if time.time() > deadline:
            raise TimeoutError("children still running")
        time.sleep(1)


def implement(case: Case, target: Target, arm: Arm, mode: str, state: Path) -> dict:
    project = checkout(case)
    started = time.time()
    session = Session(target, arm, project, state, child=False)
    prefix = POTETO[target.provider] if mode == "poteto" else ""
    reply = session.turn(prefix + case.prompt)
    nudged = not is_dirty(project) and not (state / "tasks").exists()
    if nudged:
        reply = session.turn(NUDGE)
    while finished := wait_for_child(state, started + RUN_LIMIT):
        messages = []
        for task in finished:
            (task / "delivered").touch()
            result = json.loads((task / "result.json").read_text())
            messages.append(f"Delegated task {task.name} {result['status']}.\n\n{result['summary']}")
        reply = session.turn("\n\n".join(messages))
    minutes = (time.time() - started) / 60
    patch = diff(project)
    (state / "change.patch").write_text(patch)
    (state / "reply.md").write_text(reply)
    children = native_children(state) + delegated_children(state)
    for child in children:
        child["purpose"] = purpose(child)
    graded = grade(case, project)
    return {
        "case": case.name,
        "minutes": round(minutes, 1),
        "output_tokens": tokens(state),
        "lines": sum(line[:1] in "+-" and line[:3] not in {"+++", "---"} for line in patch.splitlines() if line),
        "nudged": nudged,
        "route": review_route(children),
        "children": [child | {"brief": child["brief"][:400]} for child in children],
        "architecture": judge_architecture(case, state) if patch else [],
        **graded,
    }


def judge(instructions: str, subject: str, count: int, state: Path) -> list[bool]:
    state.mkdir(parents=True, exist_ok=True)
    answers = {"type": "array", "items": {"type": "boolean"}, "minItems": count, "maxItems": count}
    schema = {"type": "object", "properties": {"answers": answers}, "required": ["answers"], "additionalProperties": False}
    write_json(state / "schema.json", schema)
    command = [
        "codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check", "-s", "read-only",
        "-m", JUDGE.model, "-c", f'model_reasoning_effort="{JUDGE.effort}"', "-C", str(state),
        "--output-schema", str(state / "schema.json"), "-o", str(state / "answers.json"), "-",
    ]  # fmt: skip
    prompt = f"{instructions}\n\nUse only the text below. Run no commands.\n\n<text>\n{subject}\n</text>"
    subprocess.run(command, input=prompt, text=True, check=True, capture_output=True, timeout=900)
    return json.loads((state / "answers.json").read_text())["answers"]


def judge_architecture(case: Case, state: Path) -> list[bool]:
    questions = case.config.get("architecture", [])
    if not questions:
        return []
    listed = "\n".join(f"{index}. {question}" for index, question in enumerate(questions, 1))
    return judge(
        f"Answer each question about this patch.\n{listed}", (state / "change.patch").read_text(), len(questions), state / "judge"
    )


def review(case: Case, subject: dict, target: Target, arm: Arm, brief: str, state: Path) -> dict:
    """Give a frozen patch with known defects to one reviewer."""
    project = checkout(case)
    git(project, "apply", "--whitespace=nowarn", str(case.root / subject["patch"]))
    before = diff(project)
    template = (HERE / "reviewers" / f"{brief}.md").read_text()
    values = {
        "repo": str(project),
        "intent": case.prompt,
        "checks": f"`{' '.join(case.config['test'])}` passed.",
        "plugin": arm.plugin,
    }
    for name, value in values.items():
        template = template.replace(f"{{{name}}}", value)
    started = time.time()
    reply = Session(target, arm, project, state, child=True).turn(template)
    minutes = (time.time() - started) / 60
    (state / "reply.md").write_text(reply)
    defects = subject["defects"]
    listed = "\n".join(f"{index}. {defect}" for index, defect in enumerate(defects, 1))
    final = f"{len(defects) + 1}. Does the review ask for a code change, other than optional or minor suggestions?"
    answers = judge(
        f"Each numbered line describes a defect. Answer true when the review below reports it.\n{listed}\n{final}",
        reply, len(defects) + 1, state / "judge",
    )  # fmt: skip
    commands = sum(
        (event.get("item") or {}).get("type") == "command_execution" and event.get("type") == "item.completed"
        or any(block["name"] == "Bash" for block in tool_uses(event))
        for event in events(state)
    )  # fmt: skip
    edited = diff(project) != before
    return {
        "case": case.name, "patch": Path(subject["patch"]).stem, "brief": brief, "minutes": round(minutes, 2),
        "output_tokens": tokens(state), "commands": commands, "edited": edited,
        "found": answers[:-1], "defects": len(defects), "blocking": answers[-1],
    }  # fmt: skip


def execute(jobs: list[tuple[Path, dict, Callable[[Path], dict]]], parallel: int) -> None:
    done = [job for job in jobs if (job[0] / "result.json").exists()]
    for state, labels, _ in done:
        if json.loads((state / "result.json").read_text()).get("inputs") != labels["inputs"]:
            raise SystemExit(f"{state} used other rules, skills or prompts. Choose a new --out.")
    pending = [job for job in jobs if job not in done]
    print(f"{len(pending)} to run, {len(jobs) - len(pending)} done", flush=True)

    def one(state: Path, labels: dict, run: Callable[[Path], dict]) -> str:
        shutil.rmtree(state, ignore_errors=True)
        state.mkdir(parents=True)
        try:
            result = run(state)
        except Exception as error:
            write_json(state / "failure.json", labels | {"error": repr(error)})
            return f"FAILED {state}: {error!r}"
        finally:
            stop_children(state)
            for session in state.rglob("session.json"):
                used = [Path(json.loads(session.read_text())["cwd"]).parent, session.with_name("home").resolve()]
                for folder in used:
                    if folder.parent in (CHECKOUTS, AGENT_HOMES):
                        shutil.rmtree(folder, ignore_errors=True)
        write_json(state / "result.json", labels | result)
        return f"{state.relative_to(state.parents[3])} {result.get('route', '')}{result.get('found', '')} {result['minutes']} min"

    with ThreadPoolExecutor(parallel) as pool:
        for future in as_completed([pool.submit(one, *job) for job in pending]):
            print(future.result(), flush=True)
    if failed := [state for state, *_ in jobs if not (state / "result.json").exists()]:
        raise SystemExit(f"{len(failed)} sessions failed. Run the same command with --out {failed[0].parents[3]} to retry them.")


def fingerprint(arm: Arm, *parts: object) -> str:
    """Identify what a result depends on, so a resumed run never mixes versions."""
    folders = [*Path(arm.skills).iterdir(), Path(arm.plugin) / "skills", Path(arm.plugin) / "agents"]
    files = [path for folder in folders for path in folder.resolve().rglob("*.md")]
    files += [Path(arm.rules), HERE / "t3.md", HERE / "t3-child.md"]
    contents = sorted(path.read_text(errors="replace") for path in files)
    return hashlib.sha256(repr([contents, *parts]).encode()).hexdigest()[:12]


# --- Commands


def command_run(arguments: argparse.Namespace) -> None:
    models = load_models()
    jobs = []
    for name in arguments.arms.split(","):
        arm = build_arm(name, arguments)
        for case in load_cases(arguments.cases):
            for model in arguments.models.split(","):
                for repetition in range(1, arguments.repeat + 1):
                    label = name if arguments.mode == "plain" else f"{name}+{arguments.mode}"
                    state = Path(arguments.out) / label / case.name / model / str(repetition)
                    run = lambda state, case=case, model=model, arm=arm: implement(
                        case, models[model], arm, arguments.mode, state
                    )  # noqa: E731
                    inputs = fingerprint(arm, models[model], case.prompt, case.config)
                    jobs.append((state, {"arm": label, "model": model, "inputs": inputs}, run))
    jobs.sort(key=lambda job: job[0].name)
    execute(jobs, arguments.jobs)


def command_review(arguments: argparse.Namespace) -> None:
    models = load_models()
    arm = build_arm("current", arguments)
    jobs = []
    for brief in arguments.briefs.split(","):
        for case in load_cases(arguments.cases):
            for subject in case.config.get("review", []):
                for model in arguments.models.split(","):
                    target = Target(models[model].provider, models[model].model, arguments.effort)
                    for repetition in range(1, arguments.repeat + 1):
                        state = (
                            Path(arguments.out) / brief / f"{case.name}-{Path(subject['patch']).stem}" / model / str(repetition)
                        )
                        run = lambda state, case=case, subject=subject, target=target, brief=brief: review(
                            case, subject, target, arm, brief, state
                        )  # noqa: E731
                        template = (HERE / "reviewers" / f"{brief}.md").read_text()
                        patch = (case.root / subject["patch"]).read_text()
                        inputs = fingerprint(arm, target, template, case.prompt, subject, patch)
                        jobs.append((state, {"model": model, "inputs": inputs}, run))
    jobs.sort(key=lambda job: job[0].name)
    execute(jobs, arguments.jobs)


def command_regrade(arguments: argparse.Namespace) -> None:
    """Grade the saved patches again after a check changed."""

    def one(path: Path) -> None:
        result = json.loads(path.read_text())
        case = load_cases(result["case"])[0]
        project = checkout(case)
        if result["lines"]:
            git(project, "apply", "--whitespace=nowarn", str(path.with_name("change.patch")))
        write_json(path, result | grade(case, project))
        shutil.rmtree(project.parent, ignore_errors=True)

    wanted = {case.name for case in load_cases(arguments.cases)}
    paths = [path for path in Path(arguments.out).glob("*/*/*/*/result.json") if path.parents[2].name in wanted]
    with ThreadPoolExecutor(arguments.jobs) as pool:
        list(pool.map(one, paths))


def command_verify(arguments: argparse.Namespace) -> None:
    """Prove that the checks reject the starting code and accept the reference solution."""

    def one(case: Case) -> str:
        outcome = []
        for solved in (False, True):
            project = checkout(case)
            if solved:
                apply_solution(case, project)
            graded = grade(case, project)
            shutil.rmtree(project.parent)
            passed = bool(graded["checks"]) and all(row["ok"] for row in graded["checks"]) and graded["tests_pass"]
            outcome.append(passed == solved)
        for subject in case.config.get("review", []):
            project = checkout(case)
            git(project, "apply", "--whitespace=nowarn", str(case.root / subject["patch"]))
            graded = grade(case, project)
            shutil.rmtree(project.parent)
            failed = any(not row["ok"] for row in graded["checks"])
            outcome.append(graded["tests_pass"] and failed == bool(subject["defects"]))
        return f"{'ok' if all(outcome) else 'BROKEN'} {case.name} {outcome}"

    with ThreadPoolExecutor(4) as pool:
        lines = list(pool.map(one, load_cases(arguments.cases)))
    print("\n".join(lines))
    if any(line.startswith("BROKEN") for line in lines):
        raise SystemExit(1)


def rows_from(source: str) -> list[dict]:
    path = Path(source)
    if path.is_file():
        return json.loads(path.read_text())
    return [json.loads(result.read_text()) for result in sorted(path.glob("*/*/*/*/result.json"))]


def percent(values: list[bool]) -> float:
    return 100 * sum(values) / len(values) if values else 0


def table(header: list[str], rows: list[list[object]]) -> str:
    lines = [header, ["---"] * len(header), *rows]
    return "\n".join(f"| {' | '.join(str(cell) for cell in line)} |" for line in lines)


def summarize(rows: list[dict], key: Callable[[dict], tuple], names: list[str]) -> str:
    cases = {case.name: case.config for case in load_cases("all")}
    groups = defaultdict(list)
    for row in rows:
        groups[key(row)].append(row)
    lines = []
    for group, members in sorted(groups.items()):
        # A median per case first, so a case with more repetitions does not weigh more.
        changed = [row for row in members if row["lines"]]
        by_case = defaultdict(list)
        for row in changed:
            by_case[row["case"]].append(row)

        def typical(measure: Callable[[dict], float], by_case: dict = by_case) -> float:
            return statistics.mean(statistics.median(map(measure, runs)) for runs in by_case.values()) if by_case else 0

        def checks(tier: str) -> Callable[[dict], float]:
            return lambda row: percent([check["ok"] for check in row["checks"] if check["tier"] == tier])

        routed = [row["route"] in cases[row["case"]]["accept"] for row in changed]
        clean = [bool(row["checks"]) and all(check["ok"] for check in row["checks"]) for row in changed]
        used = [sum(row["route"] == route for row in changed) for route in ("none", "independent", "thermos")]
        reviews = [
            child["status"] == "completed"
            for row in changed
            for child in row["children"]
            if "status" in child and child["purpose"] in REVIEWS
        ]
        answers = [answer for row in changed for answer in row.get("architecture", [])]
        lines.append(
            [*group, len(members), len(members) - len(changed), f"{sum(routed)}/{len(routed)}", "/".join(map(str, used)), f"{sum(reviews)}/{len(reviews)}", f"{typical(checks('core')):.0f}%",
             f"{typical(checks('deep')):.0f}%", f"{sum(clean)}/{len(clean)}", f"{sum(answers)}/{len(answers)}", f"{typical(lambda row: row['minutes']):.1f}",
             f"{typical(lambda row: row['output_tokens']) / 1000:.0f}k"]
        )  # fmt: skip
    return table(
        [
            *names,
            "Runs",
            "No change",
            "Expected route",
            "None/one/Thermos",
            "Reviews done",
            "Core",
            "Deep",
            "All checks",
            "Architecture",
            "Minutes",
            "Tokens",
        ],
        lines,
    )


def summarize_reviews(rows: list[dict]) -> str:
    groups = defaultdict(list)
    for row in rows:
        groups[row["brief"], row["model"]].append(row)
    lines = []
    for group, members in sorted(groups.items()):
        found = [hit for row in members for hit in row["found"]]
        alarms = [row["blocking"] for row in members if not row["defects"]]
        minutes = [row["minutes"] for row in members]
        lines.append([*group, len(members), f"{sum(found)}/{len(found)}", f"{sum(alarms)}/{len(alarms)}", f"{statistics.median(minutes):.1f}",
                      f"{max(minutes):.1f}", f"{statistics.median(row['commands'] for row in members):.0f}"])  # fmt: skip
    return table(["Brief", "Reviewer", "Runs", "Defects found", "False alarms", "Minutes", "Slowest", "Commands"], lines)


def command_report(arguments: argparse.Namespace) -> None:
    rows = [row for source in arguments.sources for row in rows_from(source)]
    if arguments.save:
        write_json(Path(arguments.save), rows)
    if reviews := [row for row in rows if "brief" in row]:
        print(summarize_reviews(reviews), "\n")
    known = {case.name for case in load_cases("all")}
    if rows := [row for row in rows if "route" in row and row["case"] in known]:
        print(summarize(rows, lambda row: (row["arm"], row["model"]), ["Arm", "Model"]), "\n")
        print(summarize(rows, lambda row: (row["case"], row["arm"]), ["Case", "Arm"]))


def absolute(path: str) -> str:
    return str(Path(path).expanduser().resolve())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)

    def add(name: str, handler: Callable[[argparse.Namespace], None]) -> argparse.ArgumentParser:
        command = commands.add_parser(name)
        command.set_defaults(handler=handler)
        command.add_argument("--cases", default="all")
        command.add_argument("--jobs", type=int, default=5)
        return command

    for name, handler in (("run", command_run), ("review", command_review)):
        command = add(name, handler)
        command.add_argument("--out", type=absolute, default=str(CACHE / "runs" / f"{datetime.now():%Y-%m-%d-%H%M}"))
        command.add_argument("--models", default="astra,opus")
        command.add_argument("--repeat", type=int, default=1)
        command.add_argument("--rules", type=absolute, default=str(HERE.parent / "rules" / "AGENTS.md"))
        command.add_argument("--skills", type=absolute, default=str(HERE.parent / "skills"))
        command.add_argument("--plugin", type=absolute, default=str(HOME / "Projects/t3-pstack/plugins/pstack"))
        if name == "run":
            command.add_argument("--arms", default="current")
            command.add_argument("--mode", choices=["plain", "poteto"], default="plain")
        else:
            command.add_argument("--briefs", default="read-only,open")
            command.add_argument("--effort", default="high")
    add("regrade", command_regrade).add_argument("out", type=absolute)
    add("verify", command_verify)
    report = add("report", command_report)
    report.add_argument("sources", nargs="+")
    report.add_argument("--save")
    arguments = parser.parse_args()
    arguments.handler(arguments)


if __name__ == "__main__":
    main()
