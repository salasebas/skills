import re

LINE = re.compile(r"(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] \"(?P<request>[^\"]*)\" (?P<status>\d+) (?P<size>\S+)")


def parse_line(line: str) -> dict[str, str] | None:
    match = LINE.match(line)
    return match.groupdict() if match else None
