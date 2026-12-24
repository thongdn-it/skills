"""Sync the installer and catalog shipped with the frontend coordinator."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/frontend/scripts"
TD_SKILLS_SCRIPTS = ROOT / "skills/td-skills/scripts"
FILES = {
    ROOT / "tools/install_frontend_skills.py": [BUNDLE / "install_frontend_skills.py"],
    ROOT / "catalog/frontend-sources.json": [
        BUNDLE / "frontend-sources.json",
        TD_SKILLS_SCRIPTS / "frontend-sources.json",
    ],
}


def main() -> None:
    BUNDLE.mkdir(parents=True, exist_ok=True)
    TD_SKILLS_SCRIPTS.mkdir(parents=True, exist_ok=True)
    for source, destinations in FILES.items():
        data = source.read_bytes()
        for destination in destinations:
            destination.write_bytes(data)


if __name__ == "__main__":
    main()
