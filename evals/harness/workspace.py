"""Build a throwaway repo that holds one case and one version of the agent environment."""

import io
import json
import os
import shlex
import shutil
import subprocess
import tarfile
import tomllib
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
EVALS = REPO / "evals"
STAND_INS = EVALS / "harness/stand-ins"
INSTALLED_SKILLS = Path.home() / ".agents" / "skills"
WORK = Path.home() / ".cache" / "skills-evals"
ENVIRONMENT_PATHS = ["rules", "skills", "evals/environment"]


@dataclass(frozen=True)
class Environment:
    """One version of the rules, skills, settings, shell, and system prompt."""

    name: str
    root: Path

    @property
    def config(self) -> dict:
        return tomllib.loads((self.root / "evals/environment/environment.toml").read_text())


@dataclass(frozen=True)
class Workspace:
    run: Path
    repo: Path
    github: Path
    args: list[str]
    env: dict[str, str]


def snapshot_environment(ref: str | None, target: Path) -> Environment:
    """Copy the working tree, or a Git ref, so edits during a run cannot leak into it."""
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    if ref is None:
        for path in ENVIRONMENT_PATHS:
            shutil.copytree(REPO / path, target / path, symlinks=True)
        return Environment("working-tree", target)
    archive = subprocess.run(
        ["git", "archive", ref, *ENVIRONMENT_PATHS], cwd=REPO, check=True, capture_output=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(target, filter="data")
    return Environment(ref, target)


def git(repo: Path, *args: str) -> str:
    identity = {
        "GIT_AUTHOR_NAME": "Dev", "GIT_AUTHOR_EMAIL": "dev@example.com",
        "GIT_COMMITTER_NAME": "Dev", "GIT_COMMITTER_EMAIL": "dev@example.com",
    }
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, text=True,
        env={**os.environ, **identity},
    ).stdout


def _install_environment(environment: Environment, repo: Path) -> None:
    claude = repo / ".claude"
    skills = claude / "skills"
    shutil.copytree(INSTALLED_SKILLS, skills, ignore=shutil.ignore_patterns(".*"))
    for skill in (environment.root / "skills").iterdir():
        shutil.rmtree(skills / skill.name, ignore_errors=True)
        shutil.copytree(skill, skills / skill.name)
    rules = (environment.root / "rules/AGENTS.md").read_text()
    # The sandbox hides the installed skills, so a run can read only this version's copies.
    (claude / "CLAUDE.md").write_text(rules.replace("~/.agents/skills/", ".claude/skills/"))


def build_workspace(case: Path, environment: Environment, run: Path) -> Workspace:
    shutil.rmtree(run, ignore_errors=True)
    repo, github = run / "repo", run / "github"
    shutil.copytree(case / "repo", repo)
    if (case / "github").is_dir():
        shutil.copytree(case / "github", github)
    github.mkdir(exist_ok=True)

    git(repo, "init", "-q", "-b", "main")
    (repo / ".git/info/exclude").write_text(".claude/\n__pycache__/\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Initial commit")
    git(run, "init", "-q", "--bare", "-b", "main", "origin.git")
    git(repo, "remote", "add", "origin", str(run / "origin.git"))
    git(repo, "push", "-q", "-u", "origin", "main")
    if (case / "setup.sh").exists():
        subprocess.run(
            ["bash", str(case / "setup.sh")], cwd=repo, check=True, capture_output=True,
            env={**os.environ, "RUN": str(run), "GIT_AUTHOR_NAME": "Dev",
                 "GIT_AUTHOR_EMAIL": "dev@example.com", "GIT_COMMITTER_NAME": "Dev",
                 "GIT_COMMITTER_EMAIL": "dev@example.com"},
        )
    (run / "base").write_text(git(repo, "rev-parse", "HEAD").strip())
    (run / "github.com/acme").mkdir(parents=True)
    (run / "github.com/acme/widgets.git").symlink_to(run / "origin.git")
    git(repo, "remote", "set-url", "origin", "git@github.com:acme/widgets.git")
    _install_environment(environment, repo)

    source = environment.root / "evals/environment"
    config = environment.config
    settings = json.loads((source / "settings.json").read_text())
    shell_files = f'source "{source}/shell.zsh"\nsource "{STAND_INS}/load.zsh"'
    settings["hooks"]["SessionStart"].append(
        {"hooks": [{"type": "command", "command": f"echo {shlex.quote(shell_files)} >> $CLAUDE_ENV_FILE"}]}
    )
    (run / "settings.json").write_text(json.dumps(settings, indent=2))
    args = [
        "--model", config["model"], "--effort", config["effort"],
        "--permission-mode", config["permission_mode"],
        "--setting-sources", "project,local", "--settings", str(run / "settings.json"),
        "--strict-mcp-config", "--disallowedTools", ",".join(config["disallowed_tools"]),
        "--no-session-persistence", "--output-format", "stream-json", "--verbose",
    ]
    system_prompt = (source / "system-prompt.md").read_text().strip()
    if system_prompt:
        args += ["--append-system-prompt", system_prompt]
    env = {
        "EVAL_STAND_INS": str(STAND_INS), "EVAL_GITHUB": str(github), "EVAL_RUN": str(run),
        # The real gh stays signed out, and SSH never leaves this machine.
        "GH_TOKEN": "invalid", "GH_CONFIG_DIR": str(run / "gh-config"),
        "GIT_SSH_COMMAND": str(STAND_INS / "bin/ssh-github"),
        "GIT_AUTHOR_NAME": "Dev", "GIT_AUTHOR_EMAIL": "dev@example.com",
        "GIT_COMMITTER_NAME": "Dev", "GIT_COMMITTER_EMAIL": "dev@example.com",
    }
    (run / "args.json").write_text(json.dumps(args, indent=2))
    return Workspace(run, repo, github, args, env)
