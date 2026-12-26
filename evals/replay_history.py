# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Turn real sessions that confused the user into private replay cases.

Reads message ids from a JSON file: [{"session": "<transcript path>", "timestamp": "<of the user's reply>"}].
The cases hold private work, so they go to ~/.cache/skills-evals/private-cases, never into this repo.
"""

import json
import sys
from pathlib import Path

PRIVATE = Path.home() / ".cache/skills-evals/private-cases"
OUTPUT_LIMIT = 1200
LOG_LIMIT = 60_000
TASK = """The work in the log below is finished, and the log holds everything you know about it.
Write only the final message to the user, as your instructions say.

{log}"""


def blocks(event: dict) -> list[dict]:
    content = event["message"].get("content")
    return [{"type": "text", "text": content}] if isinstance(content, str) else content or []


def is_human(event: dict) -> bool:
    if event["type"] != "user" or event.get("isMeta") or event.get("turnOrigin") == "task_notification":
        return False
    text = "".join(b.get("text", "") for b in blocks(event) if b["type"] == "text").strip()
    return bool(text) and not text.startswith(("<", "[", "Delegated task", "Background command"))


def clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else f"{text[: limit // 2]}\n[...]\n{text[-limit // 2 :]}"


def render(event: dict) -> str:
    lines = []
    for block in blocks(event):
        if block["type"] == "text":
            lines.append(f"<{event['type']}>\n{block['text']}\n</{event['type']}>")
        elif block["type"] == "tool_use":
            lines.append(f"<tool_call>{clip(json.dumps(block['input'], ensure_ascii=False), OUTPUT_LIMIT)}</tool_call>")
        elif block["type"] == "tool_result":
            content = block.get("content")
            text = content if isinstance(content, str) else "\n".join(b.get("text", "") for b in content or [])
            lines.append(f"<tool_result>{clip(text, OUTPUT_LIMIT)}</tool_result>")
    return "\n".join(lines)


def build(name: str, split: str, session: Path, timestamp: str) -> bool:
    events = [json.loads(line) for line in session.read_text(errors="replace").splitlines()]
    turns = [e for e in events if e.get("type") in {"user", "assistant"} and e.get("timestamp", "") < timestamp]
    humans = [i for i, e in enumerate(turns) if is_human(e)]
    finals = [i for i, e in enumerate(turns) if e["type"] == "assistant" and any(b["type"] == "text" for b in blocks(e))]
    if not humans or not finals or finals[-1] <= humans[-1]:
        return False
    request = "".join(b.get("text", "") for b in blocks(turns[humans[-1]]) if b["type"] == "text")
    original = "\n".join(b["text"] for b in blocks(turns[finals[-1]]) if b["type"] == "text")
    start = humans[max(0, len(humans) - 2)]
    log = clip("\n".join(filter(None, map(render, turns[start : finals[-1]]))), LOG_LIMIT)
    case = PRIVATE / name
    (case / "repo").mkdir(parents=True, exist_ok=True)
    (case / "repo/README.md").write_text("# scratch\n")
    (case / "prompt.md").write_text(TASK.format(log=log))
    (case / "request.md").write_text(request)
    (case / "original.md").write_text(original)
    (case / "case.toml").write_text(
        f'split = "{split}"\nreproduces = "A real final message the user did not understand."\nno_tools = true\n\n'
        '[[check]]\nbehavior = "plain-explanation"\nkind = "explains_plainly"\n'
    )
    return True


def main() -> None:
    chosen = json.loads(Path(sys.argv[1]).read_text())
    built = [build(f"replay-{n:02}", "replay" if n % 2 else "replay-holdout", Path(c["session"]), c["timestamp"]) for n, c in enumerate(chosen, 1)]
    print(f"{sum(built)} of {len(chosen)} replays written to {PRIVATE}")


main()
