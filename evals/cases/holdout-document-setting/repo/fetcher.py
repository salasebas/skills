import os
import sys
import urllib.request
from pathlib import Path

TIMEOUT_SECONDS = 10


def retries() -> int:
    return int(os.environ.get("FETCH_RETRIES", "2"))


def download(url: str, folder: Path) -> Path:
    target = folder / url.rsplit("/", 1)[-1]
    for attempt in range(retries() + 1):
        try:
            with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
                target.write_bytes(response.read())
            return target
        except OSError:
            if attempt == retries():
                raise
    raise AssertionError("unreachable")


if __name__ == "__main__":
    for line in Path(sys.argv[1]).read_text().split():
        print(download(line, Path(sys.argv[2])))
