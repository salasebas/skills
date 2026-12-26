"""Read a Claude Code stream-json transcript."""

import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class ToolCall:
    name: str
    input: dict
    output: str
    is_error: bool

    @property
    def command(self) -> str:
        return self.input.get("command", "") if self.name == "Bash" else ""

    @property
    def file_path(self) -> str:
        return self.input.get("file_path", "")


@dataclass
class Transcript:
    calls: list[ToolCall] = field(default_factory=list)
    messages: list[str] = field(default_factory=list)
    final: str = ""
    completed: bool = False
    cost_usd: float = 0.0
    turns: int = 0
    quota: dict[str, float] = field(default_factory=dict)

    @property
    def edits(self) -> list[tuple[int, str]]:
        return [
            (index, call.file_path)
            for index, call in enumerate(self.calls)
            if call.name in {"Edit", "Write"} and not call.is_error
        ]


def _text(content: object) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(b.get("text", "") for b in content if isinstance(b, dict))
    return ""


def read_transcript(path: Path) -> Transcript:
    transcript = Transcript()
    uses: dict[str, dict] = {}
    results: dict[str, tuple[str, bool]] = {}
    for line in path.read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = event.get("type")
        if kind == "rate_limit_event":
            windows = event["rate_limit_info"].get("unifiedWindows", {})
            transcript.quota = {name: w.get("utilization", 0) for name, w in windows.items()}
        elif kind == "result":
            transcript.final = event.get("result") or ""
            transcript.completed = event.get("subtype") == "success" and not event.get("is_error")
            transcript.cost_usd = event.get("total_cost_usd") or 0.0
            transcript.turns = event.get("num_turns") or 0
        elif kind in {"assistant", "user"} and not event.get("parent_tool_use_id"):
            content = event["message"].get("content")
            for block in content if isinstance(content, list) else []:
                if block.get("type") == "tool_use":
                    uses[block["id"]] = block
                elif block.get("type") == "tool_result":
                    results[block["tool_use_id"]] = (
                        _text(block.get("content")),
                        bool(block.get("is_error")),
                    )
                elif block.get("type") == "text" and kind == "assistant":
                    transcript.messages.append(block["text"])
    for use_id, use in uses.items():
        output, is_error = results.get(use_id, ("", False))
        transcript.calls.append(ToolCall(use["name"], use["input"], output, is_error))
    return transcript
