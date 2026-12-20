"""Check portable skill discovery metadata and relative Markdown links."""

import re
import sys
from pathlib import Path


def check_skill(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    file = root / "SKILL.md"
    if not file.is_file():
        return ["SKILL.md missing"]
    content = file.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
    if not match:
        return ["frontmatter missing"]
    metadata = match.group(1)
    name = re.search(r"^name: ([a-z0-9]+(?:-[a-z0-9]+)*)$", metadata, re.M)
    if not name or name.group(1) != root.name or len(name.group(1)) > 64:
        errors.append("name must match directory and Agent Skills name rules")
    description = re.search(r"^description: (\S.+)$", metadata, re.M)
    if not description or len(description.group(1)) > 1024:
        errors.append("description must contain 1–1024 characters")
    for doc in root.rglob("*.md"):
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if "://" in link or link.startswith("#"):
                continue
            path = (doc.parent / link.split("#", 1)[0]).resolve()
            if not path.is_relative_to(root.resolve()) or not path.exists():
                errors.append(f"invalid link in {doc.relative_to(root)}: {link}")
    return errors


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    problems = check_skill(root)
    print("\n".join(problems) if problems else "Skill discovery OK")
    sys.exit(bool(problems))
