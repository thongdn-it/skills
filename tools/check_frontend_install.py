"""Verify selective local installation in isolated homes using the pinned skills CLI."""

import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "react-engineering", "nextjs-engineering", "frontend-ui", "frontend-testing",
    "frontend-review", "frontend-ci", "frontend-preview", "frontend-container",
)


def digest(directory: Path) -> dict[str, str]:
    return {
        str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in directory.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
    }


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="frontend-install-") as temp:
        for case, scope, selected in (
            ("single", "-p", SKILLS[:1]),
            ("group", "-p", SKILLS),
            ("global", "-g", SKILLS),
        ):
            base = Path(temp) / case
            home, project = base / "home", base / "project"
            home.mkdir(parents=True)
            project.mkdir()
            dest = (home if scope == "-g" else project) / ".agents/skills"
            dest.mkdir(parents=True)
            sentinel = dest / "existing-skill"
            sentinel.mkdir()
            (sentinel / "SKILL.md").write_text("untouched\n")
            env = {
                **os.environ, "HOME": str(home), "CODEX_HOME": str(home / "codex"),
                "XDG_CONFIG_HOME": str(home / "config"), "CI": "1",
                "npm_config_cache": os.path.expanduser("~/.npm"), "DISABLE_TELEMETRY": "1",
            }
            args = [
                "npx", "--offline", "--yes", "skills@1.11.0", "add", str(ROOT),
                scope, "--agent", "codex", "--copy", "-y", "--no-config", "--no-telemetry",
            ]
            for name in selected:
                args.extend(["--skill", name])
            for _ in range(2):
                subprocess.run(
                    args, cwd=project, env=env, check=True, capture_output=True, timeout=120
                )
                assert {p.name for p in dest.iterdir()} == {*selected, "existing-skill"}
                assert (sentinel / "SKILL.md").read_text() == "untouched\n"
                for name in selected:
                    assert digest(dest / name) == digest(ROOT / "skills" / name), name
            print(f"{case}: PASS ({len(selected)} skills, reinstall, unchanged sentinel)")


if __name__ == "__main__":
    main()
