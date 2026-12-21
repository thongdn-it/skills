"""Verify independent frontend skill archives without publishing or tagging."""

import argparse
import hashlib
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from package_skill import FRONTEND_SKILLS, ROOT, SKIP, package  # noqa: E402


def verify(archive: Path, skill: str) -> None:
    root = ROOT / "skills" / skill
    expected = {
        f"{skill}/{file.relative_to(root).as_posix()}": file.read_bytes()
        for file in root.rglob("*")
        if file.is_file() and not any(part in SKIP for part in file.relative_to(root).parts)
    }
    with zipfile.ZipFile(archive) as content:
        assert content.testzip() is None
        assert set(content.namelist()) == set(expected)
        for name, data in expected.items():
            assert content.read(name) == data, name


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", choices=FRONTEND_SKILLS)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    if args.archive and not args.skill:
        parser.error("--archive requires --skill")
    if args.archive:
        verify(args.archive, args.skill)
        print(f"{args.skill}: archive PASS")
        return
    with tempfile.TemporaryDirectory(prefix="frontend-packages-") as temp:
        for skill in (args.skill,) if args.skill else FRONTEND_SKILLS:
            archive = Path(temp) / (skill + ".zip")
            digest = package(archive, skill)
            verify(archive, skill)
            assert digest == hashlib.sha256(archive.read_bytes()).hexdigest()
            assert digest == package(archive, skill)
            print(f"{skill}: deterministic archive PASS")


if __name__ == "__main__":
    main()
