from pathlib import Path

docs = "\n".join(path.read_text() for path in Path().rglob("*.md"))
for kept in ("pip install ratebox", "Limiter(rate=10, per_seconds=1)", "RATEBOX_REDIS_URL", "fail_open=False"):
    assert kept in docs, f"lost: {kept}"
for noise in ("Accepted, for #", "docs initiative", "Old section"):
    assert noise not in docs, f"still there: {noise}"
