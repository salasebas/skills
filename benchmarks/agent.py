"""Run Claude Code and Codex headless, with chosen rules and skills in place of the installed ones."""

import json
import os
import shutil
import subprocess
import sys
import threading
import uuid
from dataclasses import asdict, dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path.home()
CACHE = Path(os.environ.get("XDG_CACHE_HOME", HOME / ".cache"))
# Agents see these paths, so the name says nothing about a benchmark.
AGENT_HOMES = CACHE / "agents"
MODEL_SHEET = Path(os.environ.get("XDG_CONFIG_HOME", HOME / ".config")) / "t3-pstack" / "models.md"
TURN_TIMEOUT = 40 * 60
# A compiler cache server started inside one sandbox breaks later builds.
ENVIRONMENT = os.environ | {"CARGO_NET_OFFLINE": "true", "RUSTC_WRAPPER": "", "CARGO_BUILD_RUSTC_WRAPPER": ""}

T3 = """
## T3 Code

You are running in T3 Code.

- Subagents: use your native tool for a child on your provider with your settings (Claude `Agent` with \
`run_in_background: false`, Codex `spawn_agent`, then wait). Use `delegate_task` for another provider's model, \
other settings, `isolation: "worktree"`, or a role that a skill assigns.
- Call `orchestrator_capabilities` once before the first `delegate_task`. Settings go in `target.options`.
- `delegate_task` runs async by default. End your turn when only children are left. Each finished child wakes this \
thread with its result.
- Ordinary coding tasks need no T3 tools.
"""
T3_CHILD = """
## T3 Code

You are a delegated child in T3 Code. Start no subagents unless your task says to. Your final reply goes to the \
thread that started you.
"""


@dataclass(frozen=True)
class Target:
    provider: str
    model: str
    effort: str


MODELS = {
    "astra": Target("codex", "gpt-6.3-astra", "medium"),
    "opus": Target("claudeAgent", "claude-opus-5-6", "medium"),
    "sol": Target("codex", "gpt-6.2-sol", "medium"),
}


@dataclass(frozen=True)
class Setup:
    """The instructions under test."""

    rules: str
    skills: str
    plugin: str


def write_json(path: Path, value: object) -> None:
    partial = path.with_suffix(".partial")
    partial.write_text(json.dumps(value, indent=2))
    partial.replace(path)


def system_temporary() -> list[str]:
    """macOS `mktemp` uses this folder and ignores `TMPDIR`."""
    if sys.platform != "darwin":
        return []
    return [subprocess.run(["getconf", "DARWIN_USER_TEMP_DIR"], capture_output=True, text=True, check=True).stdout.strip()]


class Session:
    """A resumable conversation. `state` holds its config, events and session id."""

    def __init__(self, target: Target, setup: Setup, cwd: Path, state: Path, *, child: bool) -> None:
        self.target, self.setup, self.cwd, self.state, self.child = target, setup, cwd, state, child
        state.mkdir(parents=True, exist_ok=True)
        # Without a writable folder, `cd $(mktemp -d)` ends in the user's home and runs tests there.
        self.temporary = cwd.parent / "tmp"
        self.temporary.mkdir(exist_ok=True)
        rules = Path(setup.rules).read_text().replace("~/.agents/skills", setup.skills)
        self.instructions = state / "instructions.md"
        self.instructions.write_text(rules + (T3_CHILD if child else T3))
        self.stub = {"command": sys.executable, "args": [str(HERE / "t3_stub.py"), str(state)]}
        prepare = {"codex": self._prepare_codex, "claudeAgent": self._prepare_claude}[target.provider]
        prepare(Path(setup.skills))
        write_json(state / "session.json", {"target": asdict(target), "setup": asdict(setup), "cwd": str(cwd)})

    def _prepare_codex(self, skills: Path) -> None:
        home = AGENT_HOMES / uuid.uuid4().hex[:8]
        codex = home / ".codex"
        codex.mkdir(parents=True)
        (self.state / "home").symlink_to(home)
        (home / ".agents").mkdir()
        (home / ".agents" / "skills").symlink_to(skills)
        (home / ".config" / "t3-pstack").mkdir(parents=True)
        shutil.copy(MODEL_SHEET, home / ".config" / "t3-pstack" / "models.md")
        (codex / "auth.json").symlink_to(HOME / ".codex" / "auth.json")
        (codex / "AGENTS.md").symlink_to(self.instructions)
        # Codex loads a plugin from its cache, in a folder named after the installed version.
        installed = next((HOME / ".codex/plugins/cache/t3-pstack/t3-pstack").iterdir())
        shutil.copytree(self.setup.plugin, codex / installed.relative_to(HOME / ".codex"))
        marketplace = Path(self.setup.plugin).parents[1]
        config = [
            # The fix is public, so keep the agent off the web. Codex apps have their own search.
            'web_search = "disabled"',
            # `codex exec resume` takes no sandbox flag and would fall back to read-only.
            'sandbox_mode = "workspace-write"',
            f'[marketplaces.t3-pstack]\nsource_type = "local"\nsource = {json.dumps(str(marketplace))}',
            '[plugins."t3-pstack@t3-pstack"]\nenabled = true',
            "[features]\napps = false",
        ]
        if not self.child:
            config.append(
                f"[mcp_servers.t3-code]\ncommand = {json.dumps(self.stub['command'])}\n"
                f'args = {json.dumps(self.stub["args"])}\ndefault_tools_approval_mode = "approve"\n'
                f"env = {{ HOME = {json.dumps(str(HOME))} }}"
            )
        (codex / "config.toml").write_text("\n\n".join(config) + "\n")

    def _prepare_claude(self, skills: Path) -> None:
        extra = self.state / "claude" / ".claude"
        extra.mkdir(parents=True)
        (extra / "skills").symlink_to(skills)
        write_json(self.state / "mcp.json", {"mcpServers": {} if self.child else {"t3-code": self.stub}})
        allowed = ["Read", "Glob", "Grep", "Edit", "Write", "Bash", "Skill", "Agent", "mcp__t3-code"]
        denied = [*(f"Read(~/{name}/**)" for name in (".ssh", ".aws", ".gnupg")), "WebFetch", "WebSearch"]
        settings = {
            "permissions": {"defaultMode": "acceptEdits", "allow": allowed, "deny": denied},
            "sandbox": {
                "enabled": True,
                "autoAllowBashIfSandboxed": True,
                "allowUnsandboxedCommands": False,
                "filesystem": {"allowWrite": [str(self.temporary), *system_temporary()]},
            },
        }
        write_json(self.state / "settings.json", settings)

    def _command(self, session_id: str | None) -> list[str]:
        target = self.target
        if target.provider == "codex":
            options = ["--json", "-m", target.model, "--effort", target.effort]
            if session_id:
                return ["codex", "exec", "resume", *options, session_id, "-"]
            return ["codex", "exec", *options, "-C", str(self.cwd), "-"]
        command = [
            "claude", "-p", "--model", target.model, "--effort", target.effort,
            "--setting-sources", "project", "--settings", str(self.state / "settings.json"),
            "--append-system-prompt-file", str(self.instructions),
            "--add-dir", str(self.state / "claude"), "--plugin-dir", self.setup.plugin,
            "--mcp-config", str(self.state / "mcp.json"), "--strict-mcp-config", "--no-chrome",
            "--output-format", "stream-json", "--verbose",
        ]  # fmt: skip
        return [*command, "--resume", session_id] if session_id else command

    def turn(self, prompt: str) -> str:
        """Run one turn and return the final message."""
        saved = self.state / "session-id"
        session_id = saved.read_text() if saved.exists() else None
        env = ENVIRONMENT | {"TMPDIR": str(self.temporary)}
        for name in ("CLAUDECODE", "CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID"):
            env.pop(name, None)
        if self.target.provider == "codex":
            home = (self.state / "home").resolve()
            env |= {
                "HOME": str(home),
                "CODEX_HOME": str(home / ".codex"),
                "XDG_CONFIG_HOME": str(home / ".config"),
                "CARGO_HOME": os.environ.get("CARGO_HOME", str(HOME / ".cargo")),
                "RUSTUP_HOME": os.environ.get("RUSTUP_HOME", str(HOME / ".rustup")),
            }
        final = ""
        with (
            (self.state / "events.jsonl").open("a") as events,
            (self.state / "stderr.log").open("a") as errors,
            subprocess.Popen(
                self._command(session_id), cwd=self.cwd, env=env, text=True,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors,
            ) as process,
        ):  # fmt: skip
            assert process.stdin and process.stdout
            timer = threading.Timer(TURN_TIMEOUT, process.kill)
            timer.daemon = True
            timer.start()
            process.stdin.write(prompt)
            process.stdin.close()
            for line in process.stdout:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                events.write(line)
                found = event.get("thread_id") or event.get("session_id")
                if found and not session_id and not event.get("parent_tool_use_id"):
                    session_id = found
                    saved.write_text(found)
                item = event.get("item") or {}
                if event.get("type") == "result":
                    final = event.get("result") or ""
                elif event.get("type") == "item.completed" and item.get("type") == "agent_message":
                    final = item["text"]
            timer.cancel()
        if process.returncode:
            raise RuntimeError(f"{self.target.model} exited {process.returncode}, see {self.state}")
        return final


def run_child(state: Path) -> None:
    """Entry point of a delegated task. Its prompt and config are already in `state`."""
    task = json.loads((state / "task.json").read_text())
    try:
        session = Session(Target(**task["target"]), Setup(**task["setup"]), Path(task["cwd"]), state, child=True)
        result = {"status": "completed", "summary": session.turn(task["prompt"])}
    except Exception as error:
        result = {"status": "failed", "summary": repr(error)}
    write_json(state / "result.json", result)


if __name__ == "__main__":
    run_child(Path(sys.argv[1]))
