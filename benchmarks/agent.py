"""Start and resume headless Claude Code and Codex sessions in an isolated home."""

import json
import os
import shutil
import subprocess
import sys
import threading
import time
import tomllib
import uuid
from dataclasses import asdict, dataclass
from pathlib import Path

from grading import OFFLINE

HERE = Path(__file__).resolve().parent
HOME = Path.home()
MODEL_SHEET = Path(os.environ.get("XDG_CONFIG_HOME", HOME / ".config")) / "t3-pstack" / "models.md"
TURN_TIMEOUT = 40 * 60
# Agents see these paths, so the name says nothing about a benchmark.
AGENT_HOMES = Path(os.environ.get("XDG_CACHE_HOME", HOME / ".cache")) / "agents"


@dataclass(frozen=True)
class Target:
    provider: str
    model: str
    effort: str


@dataclass(frozen=True)
class Arm:
    """One version of the instructions under test."""

    rules: str
    skills: str
    plugin: str


def write_json(path: Path, value: object) -> None:
    partial = path.with_suffix(".partial")
    partial.write_text(json.dumps(value, indent=2))
    partial.replace(path)


def codex_plugin(arm: Arm) -> tuple[Path, str]:
    root = Path(arm.plugin)
    while not (root / ".agents" / "plugins" / "marketplace.json").exists():
        if root == root.parent:
            raise SystemExit(f"No Codex marketplace above {arm.plugin}")
        root = root.parent
    return root, "t3-pstack@t3-pstack"


def system_temporary() -> list[str]:
    """macOS `mktemp` uses this folder and ignores `TMPDIR`."""
    if sys.platform != "darwin":
        return []
    return [subprocess.run(["getconf", "DARWIN_USER_TEMP_DIR"], capture_output=True, text=True, check=True).stdout.strip()]


class Session:
    """A resumable conversation. `state` holds its config, events and session id."""

    def __init__(self, target: Target, arm: Arm, cwd: Path, state: Path, *, child: bool) -> None:
        self.target, self.arm, self.cwd, self.state, self.child = target, arm, cwd, state, child
        state.mkdir(parents=True, exist_ok=True)
        skills = Path(arm.skills)
        context = (HERE / ("t3-child.md" if child else "t3.md")).read_text()
        rules = Path(arm.rules).read_text().replace("~/.agents/skills", str(skills))
        # Without a writable folder, `cd $(mktemp -d)` ends in the user's home and runs tests there.
        self.temporary = cwd.parent / "tmp"
        self.temporary.mkdir(exist_ok=True)
        self.instructions = state / "instructions.md"
        self.instructions.write_text(f"{rules}\n{context}")
        self.stub = {"command": sys.executable, "args": [str(HERE / "t3_stub.py"), str(state)]}
        if target.provider == "codex":
            self._prepare_codex(skills)
        elif target.provider == "claudeAgent":
            self._prepare_claude(skills)
        else:
            raise ValueError(f"Unsupported provider {target.provider}")
        write_json(state / "session.json", {"target": asdict(target), "arm": asdict(arm), "cwd": str(cwd)})

    def _prepare_codex(self, skills: Path) -> None:
        link = self.state / "home"
        if link.exists():
            return
        home = AGENT_HOMES / uuid.uuid4().hex[:8]
        home.mkdir(parents=True)
        link.symlink_to(home)
        codex = home / ".codex"
        (home / ".agents").mkdir(parents=True)
        (home / ".agents" / "skills").symlink_to(skills)
        (home / ".config" / "t3-pstack").mkdir(parents=True)
        shutil.copy(MODEL_SHEET, home / ".config" / "t3-pstack" / "models.md")
        codex.mkdir()
        (codex / "auth.json").symlink_to(HOME / ".codex" / "auth.json")
        (codex / "AGENTS.md").symlink_to(self.instructions)
        marketplace, plugin = codex_plugin(self.arm)
        cache = HOME / ".codex" / "plugins" / "cache" / "t3-pstack"
        shutil.copytree(cache, codex / "plugins" / "cache" / "t3-pstack")
        config = [
            'web_search = "disabled"',
            # `codex exec resume` takes no sandbox flag and would fall back to read-only.
            'sandbox_mode = "workspace-write"',
            f'[marketplaces.t3-pstack]\nsource_type = "local"\nsource = {json.dumps(str(marketplace))}',
            f'[plugins."{plugin}"]\nenabled = true',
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
        if extra.exists():
            return
        extra.mkdir(parents=True)
        (extra / "skills").symlink_to(skills)
        servers = {} if self.child else {"t3-code": self.stub}
        write_json(self.state / "mcp.json", {"mcpServers": servers})
        allowed = ["Read", "Glob", "Grep", "Edit", "Write", "Bash", "Skill", "Agent", "mcp__t3-code"]
        denied = [f"Read(~/{name}/**)" for name in (".ssh", ".aws", ".gnupg")]
        settings = {
            "permissions": {"defaultMode": "acceptEdits", "allow": allowed, "deny": [*denied, "WebFetch", "WebSearch"]},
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
            return ["codex", "exec", *options, "-s", "workspace-write", "-C", str(self.cwd), "-"]
        command = [
            "claude", "-p", "--model", target.model, "--effort", target.effort,
            "--setting-sources", "project", "--settings", str(self.state / "settings.json"),
            "--append-system-prompt-file", str(self.instructions),
            "--add-dir", str(self.state / "claude"), "--plugin-dir", self.arm.plugin,
            "--mcp-config", str(self.state / "mcp.json"), "--strict-mcp-config", "--no-chrome",
            "--output-format", "stream-json", "--verbose",
        ]  # fmt: skip
        return [*command, "--resume", session_id] if session_id else command

    def turn(self, prompt: str) -> str:
        """Run one turn and return the final message."""
        saved = self.state / "session-id"
        session_id = saved.read_text() if saved.exists() else None
        env = OFFLINE | {"TMPDIR": str(self.temporary)}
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
                event["_at"] = time.time()
                if spawned(event):
                    event["_dirty"] = is_dirty(self.cwd)
                events.write(json.dumps(event) + "\n")
                events.flush()
                found = event.get("thread_id") or event.get("session_id")
                if found and not session_id and not event.get("parent_tool_use_id"):
                    session_id = found
                    saved.write_text(found)
                if event.get("type") == "result":
                    final = event.get("result") or ""
                item = event.get("item") or {}
                if event.get("type") == "item.completed" and item.get("type") == "agent_message":
                    final = item["text"]
            timer.cancel()
        if process.returncode:
            raise RuntimeError(f"{self.target.model} exited {process.returncode}, see {self.state}")
        return final


def spawned(event: dict) -> bool:
    item = event.get("item") or {}
    if item.get("type") == "collab_tool_call":
        return item.get("tool") == "spawn_agent" and event.get("type") == "item.completed"
    return any(block["name"] in {"Agent", "Task"} for block in tool_uses(event))


def tool_uses(event: dict) -> list[dict]:
    """Claude Code tool calls in an event. Codex puts a plain string in `message` when it reports an error."""
    message = event.get("message")
    blocks = message.get("content") if isinstance(message, dict) else None
    return [block for block in blocks if block.get("type") == "tool_use"] if isinstance(blocks, list) else []


def is_dirty(cwd: Path) -> bool:
    """Whether the checkout differs from its single starting commit."""
    status = subprocess.run(["git", "status", "--porcelain"], cwd=cwd, capture_output=True, text=True).stdout
    commits = subprocess.run(["git", "rev-list", "--count", "HEAD"], cwd=cwd, capture_output=True, text=True).stdout
    return bool(status.strip()) or commits.strip() != "1"


def run_child(state: Path) -> None:
    """Entry point of a delegated task. Its prompt and config are already in `state`."""
    task = json.loads((state / "task.json").read_text())
    started = time.time()
    try:
        session = Session(Target(**task["target"]), Arm(**task["arm"]), Path(task["cwd"]), state, child=True)
        result = {"status": "completed", "summary": session.turn(task["prompt"])}
    except Exception as error:
        result = {"status": "failed", "summary": repr(error)}
    write_json(state / "result.json", {**result, "seconds": round(time.time() - started)})


def load_models() -> dict[str, Target]:
    return {name: Target(**row) for name, row in tomllib.loads((HERE / "models.toml").read_text()).items()}


if __name__ == "__main__":
    run_child(Path(sys.argv[1]))
