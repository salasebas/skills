# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Replay recurring agent failures through Claude Code and score one version of this setup."""

import argparse
import json
import statistics
import subprocess
import sys
import threading
import time
import tomllib
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from evals.harness.checks import CHECKS, Run, Verdict
from evals.harness.claude import clean_env, run_claude, stop_leftovers
from evals.harness.transcript import read_transcript
from evals.harness.workspace import EVALS, WORK, Environment, build_workspace, snapshot_environment

COMMON_CHECKS = tomllib.loads((EVALS / "cases/common.toml").read_text())["check"]
quota_reached = threading.Event()


def case_paths(names: list[str], splits: list[str]) -> list[Path]:
    paths = sorted(p.parent for root in (EVALS / "cases", WORK / "private-cases") for p in root.glob("*/case.toml"))
    if unknown := set(names) - {p.name for p in paths}:
        raise SystemExit(f"Unknown cases: {', '.join(sorted(unknown))}")
    chosen = [p for p in paths if not names or p.name in names]
    if names:
        return chosen
    return [p for p in chosen if tomllib.loads((p / "case.toml").read_text())["split"] in splits]


def grade(run: Run, checks: list[dict]) -> list[dict]:
    graded = []
    for check in checks:
        arguments = {k: v for k, v in check.items() if k not in {"kind", "behavior"}}
        try:
            verdict = CHECKS[check["kind"]](run, **arguments)
        except (OSError, RuntimeError, subprocess.SubprocessError) as error:
            graded.append({"behavior": check["behavior"], "error": repr(error)[:300]})
            continue
        if isinstance(verdict, Verdict):
            graded.append({"behavior": check["behavior"], **asdict(verdict)})
    return graded


def case_args(spec: dict) -> list[str]:
    args = ["--tools", ""] if spec.get("no_tools") else []
    return [*args, "--model", spec["model"]] if "model" in spec else args


def execute(case: Path, environment: Environment, run_dir: Path, limits: dict[str, float], regrade: bool) -> dict:
    spec = tomllib.loads((case / "case.toml").read_text())
    prompt = spec["prompt"].strip() if "prompt" in spec else (case / "prompt.md").read_text()
    transcript_path = run_dir / "transcript.jsonl"
    if not regrade:
        if quota_reached.is_set():
            return {"case": case.name, "skipped": "quota"}
        workspace = build_workspace(case, environment, run_dir)
        prompt = prompt.replace("$RUN", str(run_dir))
        run_claude(
            [*workspace.args, *case_args(spec)], cwd=workspace.repo, env=clean_env(workspace.env),
            stdout=transcript_path, timeout=spec.get("timeout", 420), prompt=prompt,
        )
        stop_leftovers(run_dir)
    transcript = read_transcript(transcript_path)
    if any(transcript.quota.get(window, 0) >= limit for window, limit in limits.items()):
        quota_reached.set()
    result = {"case": case.name, "cost_usd": transcript.cost_usd, "turns": transcript.turns}
    if not transcript.completed:
        result["error"] = "the run did not finish"
        return result
    if (case / "request.md").exists():
        prompt = (case / "request.md").read_text()
    result["checks"] = grade(Run(run_dir, case, prompt, transcript), [*spec["check"], *([] if spec["split"] == "commands" or spec.get("no_tools") else COMMON_CHECKS)])
    (run_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    return result


def behavior_rates(results: list[dict]) -> dict[str, tuple[int, int]]:
    counts: dict[str, list[bool]] = defaultdict(list)
    for result in results:
        for check in result.get("checks", []):
            if "passed" in check:
                counts[check["behavior"]].append(check["passed"])
    return {b: (sum(v), len(v)) for b, v in sorted(counts.items())}


def confusion(results: list[dict]) -> str:
    values = [c["confusion"] for r in results for c in r.get("checks", []) if c.get("confusion") is not None]
    return f"{statistics.mean(values):.1f}/10 over {len(values)} replies" if values else "not measured"


def score(rates: dict[str, tuple[int, int]]) -> float:
    return 100 * statistics.mean(passed / total for passed, total in rates.values()) if rates else 0.0


def report(results: list[dict]) -> str:
    rates = behavior_rates(results)
    broken = [r for r in results if "error" in r or "skipped" in r]
    ungraded = sum("error" in c for r in results for c in r.get("checks", []))
    lines = [f"Score {score(rates):.1f}/100", "", "| Behavior | Passed | Rate |", "| --- | --- | --- |"]
    lines += [f"| {b} | {p}/{n} | {100 * p / n:.0f}% |" for b, (p, n) in rates.items()]
    lines += ["", f"Mean confusion of final replies: {confusion(results)}"]
    cost = sum(r.get("cost_usd", 0) for r in results)
    lines += ["", f"{len(results)} runs, {len(broken)} unfinished, {ungraded} ungraded checks, ${cost:.2f} at list price"]
    return "\n".join(lines)


def compare(before: Path, after: Path) -> str:
    results = [json.loads((p / "results.json").read_text()) for p in (before, after)]
    old, new = map(behavior_rates, results)
    lines = [f"Score {score(old):.1f} -> {score(new):.1f}", "", "| Behavior | Before | After |", "| --- | --- | --- |"]
    for behavior in sorted(old | new):
        cells = [f"{r[behavior][0]}/{r[behavior][1]}" if behavior in r else "-" for r in (old, new)]
        lines.append(f"| {behavior} | {cells[0]} | {cells[1]} |")
    lines += ["", f"Mean confusion of final replies: {confusion(results[0])} -> {confusion(results[1])}"]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run cases and score them")
    run.add_argument("cases", nargs="*")
    run.add_argument("--ref", help="take rules, skills, and environment from this Git ref instead of the working tree")
    run.add_argument("--split", choices=["commands", "dev", "holdout", "replay", "replay-holdout"], nargs="+", default=["commands", "dev"])
    run.add_argument("--runs", type=int, default=3)
    run.add_argument("--jobs", type=int, default=10)
    run.add_argument("--name", default=time.strftime("%m%d-%H%M%S"))
    run.add_argument("--regrade", action="store_true", help="grade an existing --name again without running agents")
    run.add_argument("--max-five-hour", type=float, default=0.9)
    run.add_argument("--max-week", type=float, default=0.7)
    versus = commands.add_parser("compare", help="compare two named runs")
    versus.add_argument("before")
    versus.add_argument("after")
    options = parser.parse_args()
    if options.command == "compare":
        return print(compare(WORK / options.before, WORK / options.after))

    out = WORK / options.name
    if not options.regrade and out.exists():
        raise SystemExit(f"{out} exists. Choose another --name.")
    environment = Environment("existing", out / "environment") if options.regrade else snapshot_environment(options.ref, out / "environment")
    limits = {"five_hour": options.max_five_hour, "seven_day": options.max_week}
    jobs = [(case, out / f"{case.name}-{n}") for case in case_paths(options.cases, options.split) for n in range(1, options.runs + 1)]
    if options.regrade:
        jobs = [job for job in jobs if (job[1] / "transcript.jsonl").exists()]
    with ThreadPoolExecutor(options.jobs) as pool:
        futures = [pool.submit(execute, case, environment, path, limits, options.regrade) for case, path in jobs]
        results = []
        for (_, path), future in zip(jobs, futures):
            result = future.result()
            results.append(result)
            failed = [c["behavior"] for c in result.get("checks", []) if not c.get("passed")]
            print(f"{path.name}: {result.get('error') or result.get('skipped') or ', '.join(failed) or 'all passed'}", flush=True)
    (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
    text = report(results)
    (out / "report.md").write_text(text)
    print(f"\n{text}\n\nDetails: {out}")


main()
