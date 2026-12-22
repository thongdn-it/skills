"""Install a curated set of upstream frontend skills into a project."""

from __future__ import annotations

import argparse
import json
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "catalog/frontend-sources.json"
PROFILES = ("core", "vercel", "cloudflare", "aws", "all")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPOSITORY = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
SOURCE_PATH = re.compile(r"[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\Z")


def load_catalog(path: Path = CATALOG) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not re.fullmatch(r"skills@[0-9]+\.[0-9]+\.[0-9]+", data["installer"]):
        raise ValueError("Installer must have an exact version")
    seen = set()
    for source in data["sources"]:
        if not (
            REPOSITORY.fullmatch(source["repository"])
            and COMMIT.fullmatch(source["commit"])
            and SOURCE_PATH.fullmatch(source["path"])
        ):
            raise ValueError("Invalid pinned source")
        for name, profiles in source["skills"].items():
            if not NAME.fullmatch(name) or name in seen:
                raise ValueError(f"Invalid or duplicate skill: {name}")
            if not profiles or any(p not in PROFILES[:-1] for p in profiles):
                raise ValueError(f"Invalid profiles for {name}")
            seen.add(name)
    return data


def plan(data: dict, profiles: list[str], agents: list[str]) -> list[tuple[list[str], list[str]]]:
    result = []
    for source in data["sources"]:
        names = [
            name
            for name, groups in source["skills"].items()
            if "all" in profiles or set(groups).intersection(profiles)
        ]
        if not names:
            continue
        url = (
            f"https://github.com/{source['repository']}/tree/"
            f"{source['commit']}/{source['path']}"
        )
        command = ["npx", "--yes", data["installer"], "add", url]
        for name in names:
            command.extend(["--skill", name])
        command.extend(
            ["--agent", *agents, "--copy", "--project", "--yes",
             "--no-telemetry", "--no-config", "--no-lockfile", "--no-gitignore"]
        )
        result.append((command, names))
    return result


def install(commands: list[tuple[list[str], list[str]]], project: Path) -> None:
    destination = project / ".agents" / "skills"
    if not project.is_dir():
        raise ValueError("Project directory does not exist")
    for parent in (project / ".agents", destination):
        if parent.is_symlink():
            raise ValueError(f"Refusing symlink destination: {parent}")
    names = [name for _, group in commands for name in group]
    for name in names:
        target = destination / name
        if target.exists() or target.is_symlink():
            raise ValueError(f"Skill already exists: {target}. Move it before reinstalling.")

    # Download into an isolated directory first. A failed upstream download leaves
    # the project untouched. The CLI copies skills without executing their scripts.
    with tempfile.TemporaryDirectory(prefix="frontend-skills-") as tmp:
        stage = Path(tmp)
        for command, _ in commands:
            subprocess.run(command, cwd=stage, check=True)
        for name in names:
            skill = stage / ".agents" / "skills" / name
            if (
                skill.is_symlink()
                or not (skill / "SKILL.md").is_file()
                or any(p.is_symlink() for p in skill.rglob("*"))
            ):
                raise ValueError(f"Missing or unsafe staged skill: {name}")
        destination.mkdir(parents=True, exist_ok=True)
        for name in names:
            shutil.copytree(stage / ".agents" / "skills" / name, destination / name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", action="append", choices=PROFILES)
    parser.add_argument("--agent", action="append", choices=("codex", "antigravity"))
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        commands = plan(load_catalog(), args.profile or ["core"], args.agent or ["codex"])
        if args.dry_run:
            for command, _ in commands:
                print(shlex.join(command))
        else:
            install(commands, args.project.resolve())
            print(f"Installed {sum(len(names) for _, names in commands)} skills.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Installation failed: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
