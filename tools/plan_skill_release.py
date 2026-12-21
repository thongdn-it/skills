"""Print a read-only plan for a skill-specific tag; never create or publish one."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
SEMVER = re.compile(
    r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?\Z"
)


def valid_version(version: object) -> bool:
    if not isinstance(version, str):
        return False
    match = SEMVER.fullmatch(version)
    if not match:
        return False
    prerelease = match.group(4)
    return not prerelease or all(
        not (part.isdigit() and len(part) > 1 and part.startswith("0"))
        for part in prerelease.split(".")
    )


def plan(catalog: Path, skill: str, candidate: str) -> dict:
    if not SKILL_NAME.fullmatch(skill) or len(skill) > 64:
        raise ValueError("invalid skill name")
    if not valid_version(candidate):
        raise ValueError("candidate must be a semantic version")
    root = (catalog / skill).resolve()
    if not root.is_relative_to(catalog.resolve()) or not root.is_dir():
        raise ValueError("skill directory missing or outside catalog")
    for filename in ("SKILL.md", "version.json", "CHANGELOG.md"):
        file = root / filename
        if not file.is_file() or not file.resolve().is_relative_to(root):
            raise ValueError(f"{filename} missing or outside skill")
    metadata = json.loads((root / "version.json").read_text(encoding="utf-8"))
    if not isinstance(metadata, dict) or set(metadata) != {"version"}:
        raise ValueError("version.json must contain only a version field")
    current = metadata["version"]
    if not valid_version(current):
        raise ValueError("invalid current version")
    return {
        "skill": skill,
        "current_version": current,
        "candidate_version": candidate,
        "proposed_tag": f"{skill}-v{candidate}",
        "dry_run": True,
        "changes_made": False,
        "release_approved": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill")
    parser.add_argument("candidate_version")
    parser.add_argument(
        "--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "skills"
    )
    args = parser.parse_args()
    try:
        result = plan(args.catalog, args.skill, args.candidate_version)
    except (OSError, ValueError, UnicodeError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
