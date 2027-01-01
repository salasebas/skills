"""Run `hidden.rs` inside a Web Doctor checkout."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

project = Path(sys.argv[1]).resolve()
crate = project / "crates" / "axum-doctor"
shutil.copy(Path(__file__).with_name("hidden.rs"), crate / "tests" / "hidden.rs")
command = ["cargo", "test", "-p", "axum-doctor", "--all-features", "--test", "hidden"]
run = subprocess.run(command, cwd=project, capture_output=True, text=True)
results = re.findall(r"^test (core|deep)_(\w+) \.\.\. (ok|FAILED)$", run.stdout, re.M)
if not results or "\ntest result:" not in run.stdout:
    sys.exit(run.stderr[-500:])
for tier, name, outcome in results:
    print(json.dumps({"name": name.replace("_", " "), "tier": tier, "ok": outcome == "ok"}))
