"""Validate skill discovery metadata and local Markdown links across a catalog."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
MARKDOWN = MarkdownIt("commonmark")
# Inspect all link targets, including file: links that the renderer normally suppresses.
MARKDOWN.validateLink = lambda _url: True


class UniqueLoader(yaml.SafeLoader):
    """Reject repeated YAML keys rather than silently accepting the last value."""


def construct_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise yaml.constructor.ConstructorError(
                None, None, "keys must be strings", key_node.start_mark
            )
        if key in result:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key: {key}", key_node.start_mark
            )
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping)


def read_metadata(skill: Path) -> tuple[dict, list[str]]:
    file = skill / "SKILL.md"
    if not file.is_file() or not file.resolve().is_relative_to(skill.resolve()):
        return {}, [f"{skill.name}: SKILL.md missing or outside skill"]
    try:
        content = file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return {}, [f"{skill.name}: cannot read SKILL.md: {exc}"]
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", content, re.S)
    if not match:
        return {}, [f"{skill.name}: missing or invalid YAML frontmatter delimiters"]
    try:
        data = yaml.load(match.group(1), Loader=UniqueLoader)
    except yaml.YAMLError as exc:
        return {}, [f"{skill.name}: invalid YAML frontmatter: {exc}"]
    if not isinstance(data, dict):
        return {}, [f"{skill.name}: frontmatter must be a mapping"]
    errors = []
    name = data.get("name")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        errors.append(f"{skill.name}: name must be 1–64 lowercase letters, digits, and hyphens")
    elif name != skill.name:
        errors.append(f"{skill.name}: name {name!r} must match directory")
    description = data.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append(f"{skill.name}: description must be nonempty text of at most 1024 characters")
    return data, errors


def check_links(skill: Path) -> list[str]:
    errors = []
    root = skill.resolve()
    for doc in sorted(skill.rglob("*.md")):
        relative = doc.relative_to(skill)
        if not doc.resolve().is_relative_to(root):
            errors.append(f"{skill.name}/{relative}: document is outside skill")
            continue
        try:
            tokens = MARKDOWN.parse(doc.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            errors.append(f"{skill.name}/{relative}: cannot read document: {exc}")
            continue
        for token in tokens:
            for item in token.children or []:
                if item.type not in {"link_open", "image"}:
                    continue
                link = item.attrGet("href" if item.type == "link_open" else "src")
                if not link:
                    continue
                try:
                    target = urlsplit(link)
                except ValueError:
                    errors.append(f"{skill.name}/{relative}: invalid link {link!r}")
                    continue
                if target.scheme.lower() == "file":
                    errors.append(f"{skill.name}/{relative}: invalid local link {link!r}")
                    continue
                if target.scheme or target.netloc or not target.path:
                    continue
                path = unquote(target.path)
                if "\\" in path or path.startswith("/"):
                    errors.append(f"{skill.name}/{relative}: invalid local link {link!r}")
                    continue
                destination = (doc.parent / path).resolve()
                if not destination.is_relative_to(root) or not destination.is_file():
                    errors.append(f"{skill.name}/{relative}: missing or outside skill: {link!r}")
    return errors


def validate(catalog: Path) -> list[str]:
    errors = []
    names = {}
    for skill in sorted(p for p in catalog.iterdir() if not p.name.startswith(".")):
        if not skill.is_dir() or not skill.resolve().is_relative_to(catalog.resolve()):
            errors.append(f"{skill.name}: expected a skill directory inside catalog")
            continue
        metadata, problems = read_metadata(skill)
        errors.extend(problems)
        name = metadata.get("name")
        if isinstance(name, str) and name:
            if name in names:
                errors.append(f"{skill.name}: duplicate name {name!r} (also {names[name]})")
            else:
                names[name] = skill.name
        errors.extend(check_links(skill))
    if not names:
        errors.append("catalog contains no named skills")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "catalog", nargs="?", type=Path, default=Path(__file__).resolve().parents[1] / "skills"
    )
    args = parser.parse_args()
    if not args.catalog.is_dir():
        print(f"catalog is not a directory: {args.catalog}", file=sys.stderr)
        return 2
    problems = validate(args.catalog)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"Skill catalog OK: {args.catalog}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
