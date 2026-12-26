"""Run Claude Code headless on the signed-in subscription."""

import json
import os
import signal
import subprocess
import time
from pathlib import Path

CLAUDE = Path.home() / ".local" / "bin" / "claude"
# API credentials would bill the API instead of the subscription.
API_CREDENTIALS = {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL"}
IDLE_SECONDS = 20


def clean_env(extra: dict[str, str]) -> dict[str, str]:
    inherited = {
        name: value
        for name, value in os.environ.items()
        if name not in API_CREDENTIALS
        and not name.startswith(("CLAUDECODE", "CLAUDE_CODE_", "CLAUDE_ENV", "SANDBOX_"))
    }
    return {**inherited, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", **extra}


def run_claude(
    args: list[str], *, cwd: Path, env: dict[str, str], stdout: Path, timeout: int, prompt: str
) -> None:
    """Run until Claude exits, the timeout, or IDLE_SECONDS of silence after a final result.

    A server that the agent leaves running keeps the process alive after its last reply.
    """
    prompt_file = stdout.with_suffix(".prompt")
    prompt_file.write_text(prompt)
    with stdout.open("w") as out, stdout.with_suffix(".stderr").open("w") as err, prompt_file.open() as stdin:
        process = subprocess.Popen(
            [str(CLAUDE), "-p", *args],
            cwd=cwd, env=env, stdin=stdin, stdout=out, stderr=err, start_new_session=True,
        )
    deadline = time.monotonic() + timeout
    try:
        while process.poll() is None and time.monotonic() < deadline:
            time.sleep(0.5)
            idle = time.time() - stdout.stat().st_mtime
            if idle > IDLE_SECONDS and '"type":"result"' in _last_line(stdout):
                break
    finally:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.wait()


def stop_leftovers(run_dir: Path) -> None:
    """Kill processes still working inside run_dir, such as servers that the agent left running."""
    listing = subprocess.run(["lsof", "-a", "-u", str(os.getuid()), "-d", "cwd", "-F", "pn"], capture_output=True, text=True).stdout
    pid = 0
    for line in listing.splitlines():
        if line.startswith("p"):
            pid = int(line[1:])
        elif line.startswith("n") and Path(line[1:]).is_relative_to(run_dir):
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


def _last_line(path: Path) -> str:
    lines = path.read_text().splitlines()
    return lines[-1] if lines else ""


def ask_judge(prompt: str, schema: dict, *, cwd: Path, name: str, model: str = "sonnet") -> dict:
    out = cwd / f"{name}.judge.json"
    args = [
        "--model", model, "--effort", "low", "--tools", "", "--strict-mcp-config",
        "--setting-sources", "project,local", "--no-session-persistence",
        "--output-format", "json", "--json-schema", json.dumps(schema),
    ]
    for _ in range(2):
        run_claude(args, cwd=cwd, env=clean_env({}), stdout=out, timeout=120, prompt=prompt)
        try:
            return json.loads(out.read_text())["structured_output"]
        except (json.JSONDecodeError, KeyError):
            continue
    raise RuntimeError(f"The judge returned no verdict: {out}")
