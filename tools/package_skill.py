"""Build and verify a deterministic, self contained skill archive."""

import argparse
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/taskrudder"
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(ROOT / "tools"))

from taskrudder_core.security import scan_file  # noqa: E402

SKIP = {"__pycache__", ".venv", ".pytest_cache", ".ruff_cache"}
EXTENSIONS = {".md", ".py", ".json", ".toml", ".txt", ".yml"}
FRONTEND_SKILLS = (
    "react-engineering", "nextjs-engineering", "frontend-ui", "frontend-testing",
    "frontend-review", "frontend-ci", "frontend-preview", "frontend-container",
)


def package(output: Path, name: str = "taskrudder") -> str:
    if name not in {"taskrudder", "ads-audit", *FRONTEND_SKILLS}:
        raise ValueError("unknown skill")
    skill = ROOT / "skills" / name
    if name == "taskrudder":
        subprocess.run(
            [sys.executable, str(skill / "scripts/check_skill.py"), str(skill)], check=True
        )
    else:
        from validate_skills import check_links, read_metadata
        _, errors = read_metadata(skill)
        errors.extend(check_links(skill))
        if errors:
            raise ValueError("; ".join(errors))
    if (skill / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
        raise ValueError("skill license differs from root license")
    files = []
    for path in sorted(skill.rglob("*")):
        rel = path.relative_to(skill)
        if any(part in SKIP or part.endswith(".egg-info") for part in rel.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"symlink forbidden: {rel}")
        if path.is_dir():
            if path.name.startswith("."):
                raise ValueError("private workspace directory forbidden")
            continue
        if path.name != "LICENSE" and path.suffix not in EXTENSIONS:
            raise ValueError(f"unexpected file: {rel}")
        findings = scan_file(path)
        if findings:
            raise ValueError(f"scan failed for {rel}: {', '.join(findings)}")
        files.append((rel, path))
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for rel, path in files:
            info = zipfile.ZipInfo(name + "/" + rel.as_posix(), (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or name + "/SKILL.md" not in archive.namelist():
            raise ValueError("invalid archive")
    return hashlib.sha256(output.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--skill", choices=("taskrudder", "ads-audit", *FRONTEND_SKILLS), default="taskrudder"
    )
    args = parser.parse_args()
    print(package(args.output, args.skill))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
