"""Prepare a case, and grade what an agent left in it."""

import fcntl
import json
import os
import shutil
import subprocess
import sys
import tomllib
import uuid
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKOUTS = Path("/tmp").resolve() / "checkouts"
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "workflow-bench"
IDENTITY = ["-c", "user.name=Bench", "-c", "user.email=bench@localhost", "-c", "commit.gpgsign=false"]
# A cache server started inside one sandbox breaks every later build, so compile without `sccache`.
OFFLINE = os.environ | {"CARGO_NET_OFFLINE": "true", "RUSTC_WRAPPER": "", "CARGO_BUILD_RUSTC_WRAPPER": ""}


@dataclass(frozen=True)
class Case:
    name: str
    config: dict

    @property
    def root(self) -> Path:
        return HERE / "cases" / self.name

    @property
    def prompt(self) -> str:
        return (self.root / "prompt.md").read_text()


def load_cases(names: str) -> list[Case]:
    found = {path.parent.name: path for path in sorted((HERE / "cases").glob("*/case.toml"))}
    wanted = list(found) if names == "all" else names.split(",")
    if unknown := set(wanted) - set(found):
        raise SystemExit(f"Unknown cases: {', '.join(sorted(unknown))}")
    return [Case(name, tomllib.loads(found[name].read_text())) for name in wanted]


def git(cwd: Path, *arguments: str) -> str:
    command = ["git", *IDENTITY, *arguments]
    return subprocess.run(command, cwd=cwd, check=True, capture_output=True, text=True).stdout


def copy_tree(source: Path, target: Path) -> None:
    """Clone on APFS, so a prepared build directory costs nothing."""
    target.parent.mkdir(parents=True, exist_ok=True)
    flags = "-Rc" if sys.platform == "darwin" else "-a"
    subprocess.run(["cp", flags, str(source), str(target)], check=True)


def prepared(case: Case) -> Path:
    """Build the starting checkout once. It has one commit, so the real fix is not in its history."""
    base = CACHE / "bases" / case.name
    base.parent.mkdir(parents=True, exist_ok=True)
    with base.with_suffix(".lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        seed = case.root / "seed"
        newest = max((path.stat().st_mtime for path in [case.root / "case.toml", *seed.rglob("*")]), default=0)
        ready = base / ".git" / "bench-ready"
        if ready.exists() and ready.stat().st_mtime > newest:
            return base
        shutil.rmtree(base, ignore_errors=True)
        if source := case.config.get("source"):
            git(base.parent, "init", "-q", str(base))
            git(base, "fetch", "-q", "--depth", "1", source["repo"], source["commit"])
            git(base, "checkout", "-q", "FETCH_HEAD")
            shutil.rmtree(base / ".git")
        else:
            shutil.copytree(seed, base)
        git(base, "init", "-q", "-b", "main")
        git(base, "add", "-A")
        git(base, "commit", "-q", "-m", "Initial commit")
        git(base, "update-ref", "refs/start", "HEAD")
        if setup := case.config.get("setup"):
            subprocess.run(setup, cwd=base, check=True, capture_output=True, env=OFFLINE)
        ready.touch()
    return base


def checkout(case: Case) -> Path:
    """A fresh copy at a path that says nothing about a benchmark."""
    target = CHECKOUTS / uuid.uuid4().hex[:8] / case.name
    copy_tree(prepared(case), target)
    return target


def apply_solution(case: Case, project: Path) -> None:
    if (patch := case.root / "solution.patch").exists():
        git(project, "apply", str(patch))
    else:
        shutil.copytree(case.root / "solution", project, dirs_exist_ok=True)


def diff(project: Path) -> str:
    git(project, "add", "-A", "-N")
    # Against the starting commit, because the agent may have committed its work.
    return git(project, "diff", "refs/start")


def grade(case: Case, project: Path) -> dict:
    """Run the hidden checks in a copy, so nothing leaks into the agent's checkout."""
    copy = project.with_name(f"{case.name}-graded")
    shutil.rmtree(copy, ignore_errors=True)
    copy_tree(project, copy)
    command = [*case.config["checks"], str(copy)]
    try:
        # First, because the checks may add their own test files.
        own = subprocess.run(case.config["test"], cwd=copy, capture_output=True, timeout=600, env=OFFLINE)
        tests_pass = own.returncode == 0
        run = subprocess.run(command, cwd=case.root, capture_output=True, text=True, timeout=600, env=OFFLINE)
        rows = [json.loads(line) for line in run.stdout.splitlines() if line.startswith("{")]
        error = run.stderr[-500:] if run.returncode else ""
        if run.returncode:
            rows += [{"name": "the checks finish", "tier": tier, "ok": False, "error": error} for tier in ("core", "deep")]
    except subprocess.TimeoutExpired:
        rows, error, tests_pass = [], "timed out", False
    finally:
        shutil.rmtree(copy, ignore_errors=True)
    return {"checks": rows, "error": error, "tests_pass": tests_pass}
