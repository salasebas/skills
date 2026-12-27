# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///

import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
RULES = ROOT / "rules" / "AGENTS.md"
README = ROOT / "README.md"

SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
CODE_SPAN = re.compile(r"`([^`]+)`")
INSTALLED_LINK = re.compile(r"\[`([^`]+)`\]\(https://")
SKILL_PATH = re.compile(r"^~/\.agents/skills/([^/]+)/SKILL\.md$")
NOT_SKILLS = {"AGENTS.md", "CLAUDE.md", "~/.agents/skills/<name>/SKILL.md"}
REQUIRED_SKILLS = {
    "babysit-pr",
    "benchmark-checklist",
    "blast-radius",
    "deslop",
    "no-comments",
    "pr",
    "tdd",
    "test-design",
}


@dataclass(frozen=True)
class Problem:
    path: Path
    message: str

    def __str__(self) -> str:
        return f"{self.path.relative_to(ROOT)}: {self.message}"


def strip_code_blocks(text: str) -> list[str]:
    lines: list[str] = []
    in_block = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_block = not in_block
            lines.append("")
            continue
        lines.append("" if in_block else line)
    return lines


def github_slugs(markdown: Path) -> set[str]:
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    for line in strip_code_blocks(markdown.read_text()):
        match = HEADING.match(line)
        if not match:
            continue
        base = re.sub(r"[^\w\- ]", "", match.group(1).strip().lower()).replace(" ", "-")
        count = seen.get(base, 0)
        seen[base] = count + 1
        slugs.add(base if count == 0 else f"{base}-{count}")
    return slugs


def check_links(markdown: Path) -> list[Problem]:
    problems: list[Problem] = []
    for line in strip_code_blocks(markdown.read_text()):
        for target in LINK.findall(CODE_SPAN.sub("", line)):
            if re.match(r"^[a-z]+:", target):
                continue
            path_part, _, anchor = target.partition("#")
            linked = (markdown.parent / path_part).resolve() if path_part else markdown
            if not linked.exists():
                problems.append(Problem(markdown, f"link to missing file: {target}"))
                continue
            if anchor and linked.suffix == ".md" and anchor not in github_slugs(linked):
                problems.append(Problem(markdown, f"link to missing heading: {target}"))
    return problems


def frontmatter(skill_md: Path) -> dict[str, str]:
    lines = skill_md.read_text().splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return {}
    fields: dict[str, str] = {}
    for line in lines[1 : lines.index("---", 1)]:
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip().strip("'\"")
    return fields


def check_skill(skill_dir: Path) -> list[Problem]:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [Problem(skill_dir, "no SKILL.md")]
    fields = frontmatter(skill_md)
    name = fields.get("name", "")
    description = fields.get("description", "")
    problems: list[Problem] = []
    if name != skill_dir.name:
        problems.append(Problem(skill_md, f"name {name!r} does not match its directory"))
    if not SKILL_NAME.match(name) or len(name) > 64:
        problems.append(Problem(skill_md, f"name {name!r} breaks the Agent Skills name rules"))
    if not 1 <= len(description) <= 1024:
        problems.append(Problem(skill_md, f"description is {len(description)} characters, not 1 to 1024"))
    return problems


def section(text: str, heading: str) -> str:
    match = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^#{{1,{heading.count('#')}}} |\Z)", text, re.S | re.M)
    return match.group(1) if match else ""


def listed_skills(text: str) -> set[str]:
    return set(INSTALLED_LINK.findall(text))


def check_skill_pointers(known: set[str]) -> list[Problem]:
    problems: list[Problem] = []
    for token in CODE_SPAN.findall(section(RULES.read_text(), "## Skills")):
        if token in NOT_SKILLS:
            continue
        path = SKILL_PATH.match(token)
        name = path.group(1) if path else token.split()[0]
        if name not in known:
            problems.append(Problem(RULES, f"names skill `{name}`, which is neither in skills/ nor listed in README.md"))
    return problems


def main() -> int:
    kept = {d.name for d in SKILLS.iterdir() if d.is_dir()}
    groups = section(README.read_text(), "## Installed")
    installed = listed_skills(groups)
    always = listed_skills(section(groups, "### Always"))
    bundled = listed_skills(section(groups, "### Provided by t3-pstack"))
    problems: list[Problem] = []
    for name in sorted(always & bundled):
        problems.append(Problem(README, f"`{name}` is both in Always and provided by t3-pstack"))
    for name in sorted(REQUIRED_SKILLS - kept - always - bundled):
        problems.append(Problem(README, f"required skill `{name}` must be in skills/, Always or Provided by t3-pstack"))
    for skill_dir in sorted(SKILLS.iterdir()):
        if skill_dir.is_dir():
            problems += check_skill(skill_dir)
    for name in sorted(kept & installed):
        problems.append(Problem(README, f"`{name}` is kept in skills/ and also listed under Installed"))
    problems += check_skill_pointers(kept | installed)
    markdown_files = [*ROOT.glob("*.md"), *(ROOT / "rules").glob("*.md"), *SKILLS.rglob("*.md")]
    for markdown in sorted(p for p in markdown_files if not p.is_symlink()):
        problems += check_links(markdown)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
