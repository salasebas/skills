import argparse
from pathlib import Path


def folder_sizes(root: Path) -> list[tuple[str, int]]:
    sizes = [
        (child.name, sum(f.stat().st_size for f in child.rglob("*") if f.is_file()))
        for child in root.iterdir()
        if child.is_dir()
    ]
    return sorted(sizes, key=lambda item: (-item[1], item[0]))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="diskuse")
    parser.add_argument("root", type=Path)
    parser.add_argument("--top", type=int, default=5)
    options = parser.parse_args(argv)
    for name, size in folder_sizes(options.root)[: options.top]:
        print(f"{size:>12}  {name}")


if __name__ == "__main__":
    main()
