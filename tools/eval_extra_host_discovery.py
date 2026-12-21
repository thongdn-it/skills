"""Check Claude and Gemini skill discovery in an isolated, unauthenticated project.

This does not verify model activation. Gemini's list command uses a dummy key
for local initialization. Claude's print command may exit with a login error
after emitting its initialization event.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("taskrudder", "ads-audit")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claude", default="claude")
    parser.add_argument("--gemini", default="gemini")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="skill-host-check-") as tmp:
        project = Path(tmp).resolve()
        subprocess.run(["git", "init", "-q", tmp], check=True)
        for directory in (".agents/skills", ".claude/skills"):
            for skill in SKILLS:
                shutil.copytree(
                    ROOT / "skills" / skill,
                    project / directory / skill,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                )
        home = project / "home"
        home.mkdir()
        trust = project / "trusted.json"
        trust.write_text(json.dumps({str(project): "TRUST_FOLDER"}), encoding="utf-8")
        env = {
            "PATH": os.environ["PATH"],
            "HOME": str(home),
            "NO_COLOR": "1",
            "CI": "1",
            "DISABLE_TELEMETRY": "1",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
            "GEMINI_CLI_TELEMETRY_ENABLED": "false",
            "GEMINI_CLI_TRUSTED_FOLDERS_PATH": str(trust),
            "GEMINI_API_KEY": "synthetic-offline-discovery-only",
        }
        gemini = subprocess.run(
            [args.gemini, "skills", "list"],
            cwd=project,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        output = re.sub(r"\x1b\[[0-9;]*m", "", gemini.stdout + gemini.stderr)
        gemini_found = {
            skill: str(project / ".agents/skills" / skill / "SKILL.md") in output
            for skill in SKILLS
        }
        # Do not pass the dummy Gemini key to Claude.
        claude_env = {key: value for key, value in env.items() if key != "GEMINI_API_KEY"}
        claude = subprocess.run(
            [
                args.claude,
                "-p",
                "--output-format",
                "stream-json",
                "--verbose",
                "--no-session-persistence",
                "--setting-sources",
                "project",
                "--strict-mcp-config",
                "--permission-mode",
                "dontAsk",
                "--tools",
                "Read,Skill",
                "--",
                "Draft a synthetic sprint report.",
            ],
            cwd=project,
            env=claude_env,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        events = []
        for line in claude.stdout.splitlines():
            try:
                events.append(json.loads(line))
            except ValueError:
                continue
        init = next(
            (e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {}
        )
        claude_found = {skill: skill in init.get("skills", []) for skill in SKILLS}
        print(
            json.dumps(
                {
                    "gemini": {
                        "exit_code": gemini.returncode,
                        "project_discovery": gemini_found,
                        "activation": "NOT_RUN",
                    },
                    "claude": {
                        "exit_code": claude.returncode,
                        "discovery": claude_found,
                        "activation": "NOT_RUN",
                    },
                },
                indent=2,
            )
        )
        return int(
            not (
                gemini.returncode == 0 and all(gemini_found.values()) and all(claude_found.values())
            )
        )


if __name__ == "__main__":
    raise SystemExit(main())
