import timeit

from parse import parse_line

ROW = '10.0.0.1 - - [01/Dec/2026:10:00:00 +0000] "GET /a HTTP/1.1" 200 512'
WORKLOADS = {
    "W1-short": ROW,
    "W2-longpath": ROW.replace("/a", "/" + "a" * 2000),
    "W3-malformed": ROW.replace('"', ""),
}


def main() -> None:
    for name, line in WORKLOADS.items():
        best = min(timeit.repeat(lambda: parse_line(line), number=20000, repeat=5))
        print(f"{name}\tp0={best / 20000 * 1e9:.0f}ns/op\tn=100000")


if __name__ == "__main__":
    main()
