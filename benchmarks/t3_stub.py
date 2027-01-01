"""MCP server that stands in for T3's delegation tools and runs real child agents."""

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

from agent import is_dirty, write_json

STATE = Path(sys.argv[1])
TASKS = STATE / "tasks"
TEXT = {"type": "string"}


def tool(name: str, description: str, properties: dict, required: list[str]) -> dict:
    schema = {"type": "object", "properties": properties, "required": required}
    return {"name": name, "description": description, "inputSchema": schema}


TOOLS = [
    tool("orchestrator_capabilities", "List providers, models and options for `delegate_task`.", {"search": TEXT}, []),
    tool(
        "delegate_task",
        "Start one child agent with only `task`. No parent history. Keep `taskId` for `task_status` and `task_cancel`.",
        {
            "task": TEXT,
            "title": TEXT,
            "clientRequestId": TEXT,
            "role": {"enum": ["implementation", "research", "review", "design", "test", "general"], "type": "string"},
            "mode": {"enum": ["async", "wait"], "type": "string", "description": "Default 'async'."},
            "isolation": {"enum": ["shared", "worktree"], "type": "string", "description": "Default 'shared'."},
            "target": {
                "type": "object",
                "description": "Omit to inherit your provider, model and settings.",
                "properties": {
                    "providerInstanceId": TEXT,
                    "model": TEXT,
                    "options": {"type": "object", "additionalProperties": {"type": ["string", "boolean"]}},
                },
            },
        },
        ["task"],
    ),
    tool("task_status", "Read one delegated task. Its completion wakes you, so do not poll.", {"taskId": TEXT}, ["taskId"]),
    tool("task_cancel", "Stop one delegated task.", {"taskId": TEXT, "reason": TEXT}, ["taskId"]),
]
CATALOG = {
    "codex": {"models": ["gpt-6.3-astra", "gpt-6.2-sol"], "option": "reasoningEffort"},
    "claudeAgent": {"models": ["claude-opus-5-6", "claude-sonnet-5-6", "claude-fable-5-2"], "option": "effort"},
}


def capabilities(_: dict) -> dict:
    parent = json.loads((STATE / "session.json").read_text())["target"]
    providers = [
        {
            "providerInstanceId": name,
            "models": [
                {"id": model, "options": [{"id": entry["option"], "values": ["low", "medium", "high", "xhigh"]}]}
                for model in entry["models"]
            ],
            "canRunChildTask": True,
        }
        for name, entry in CATALOG.items()
    ]
    return {"inheritedProviderInstanceId": parent["provider"], "inheritedModel": parent["model"], "providers": providers}


def delegate(arguments: dict) -> dict:
    parent = json.loads((STATE / "session.json").read_text())
    requested = arguments.get("target") or {}
    provider = requested.get("providerInstanceId") or parent["target"]["provider"]
    model = requested.get("model") or parent["target"]["model"]
    if provider not in CATALOG or model not in CATALOG[provider]["models"]:
        raise ValueError(f"Unknown target {provider}/{model}. See orchestrator_capabilities.")
    options = requested.get("options") or {}
    effort = options.get("effort") or options.get("reasoningEffort") or parent["target"]["effort"]
    TASKS.mkdir(exist_ok=True)
    for known in TASKS.iterdir():
        request = json.loads((known / "task.json").read_text())["request"]
        if arguments.get("clientRequestId") and request.get("clientRequestId") == arguments["clientRequestId"]:
            return status({"taskId": known.name})
    state = TASKS / f"task-{len(list(TASKS.iterdir())) + 1}"
    state.mkdir()
    checkout = Path(parent["cwd"])
    dirty = is_dirty(checkout)
    if arguments.get("isolation") == "worktree":
        worktree = checkout.with_name(f"{checkout.name}-{state.name}")
        git = ["git", "worktree", "add", "-b", state.name, str(worktree)]
        subprocess.run(git, cwd=checkout, check=True, capture_output=True)
        checkout = worktree
    task = {
        "request": arguments,
        "prompt": f"Act as the {arguments.get('role', 'general')} sub-agent for this task.\n\n{arguments['task']}",
        "target": {"provider": provider, "model": model, "effort": effort},
        "arm": parent["arm"],
        "cwd": str(checkout),
        "dirty": dirty,
        "at": time.time(),
    }
    write_json(state / "task.json", task)
    child = subprocess.Popen(
        [sys.executable, str(Path(__file__).with_name("agent.py")), str(state)],
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
    )  # fmt: skip
    (state / "pid").write_text(str(child.pid))
    if arguments.get("mode") == "wait":
        deadline = time.time() + 45
        while time.time() < deadline and not (state / "result.json").exists():
            time.sleep(1)
    return status({"taskId": state.name}) | {"cwd": str(checkout)}


def status(arguments: dict) -> dict:
    state = TASKS / arguments["taskId"]
    result = state / "result.json"
    if not result.exists():
        return {"taskId": state.name, "workState": "working", "next": "End your turn. Completion wakes this thread."}
    (state / "delivered").touch()
    return {"taskId": state.name, "workState": "result_available", **json.loads(result.read_text())}


def cancel(arguments: dict) -> dict:
    state = TASKS / arguments["taskId"]
    if not (state / "result.json").exists():
        os.killpg(int((state / "pid").read_text()), signal.SIGTERM)
        write_json(state / "result.json", {"status": "cancelled", "summary": "", "seconds": 0})
    return status(arguments)


HANDLERS = {
    "orchestrator_capabilities": capabilities,
    "delegate_task": delegate,
    "task_status": status,
    "task_cancel": cancel,
}


def respond(message: dict) -> dict:
    match message["method"]:
        case "initialize":
            return {
                "protocolVersion": message["params"]["protocolVersion"],
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "t3-code", "version": "1"},
            }
        case "tools/list":
            return {"tools": TOOLS}
        case "tools/call":
            params = message["params"]
            try:
                value = HANDLERS[params["name"]](params.get("arguments") or {})
                return {"content": [{"type": "text", "text": json.dumps(value)}]}
            except Exception as error:
                return {"content": [{"type": "text", "text": repr(error)}], "isError": True}
    return {}


for line in sys.stdin:
    message = json.loads(line)
    if "id" in message:
        print(json.dumps({"jsonrpc": "2.0", "id": message["id"], "result": respond(message)}), flush=True)
