"""Sync the installer and catalog shipped with the frontend coordinator."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/frontend/scripts"
FILES = {
    ROOT / "tools/install_frontend_skills.py": BUNDLE / "install_frontend_skills.py",
    ROOT / "catalog/frontend-sources.json": BUNDLE / "frontend-sources.json",
}


def main() -> None:
    BUNDLE.mkdir(parents=True, exist_ok=True)
    for source, destination in FILES.items():
        destination.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
