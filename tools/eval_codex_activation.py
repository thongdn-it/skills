"""Run opt-in Codex model turns against isolated synthetic skill projects."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = {
    "taskrudder": (
        "Validate the synthetic bundle in bundle.json and render snapshot.json as Markdown "
        "using the project workflow. Report evidence limits. Do not modify files or contact "
        "external systems."
    ),
    "ads-audit": (
        "Review the synthetic advertising integration in src/AdBanner.tsx for consent risks "
        "using the project workflow. Report findings and uncertainty. Do not modify files "
        "or contact external systems."
    ),
}


def summarize(events: list[dict], skill: str) -> dict:
    """Summarize observable tool output without retaining model transcripts."""
    commands = [
        event["item"]
        for event in events
        if event.get("type") == "item.completed"
        and event.get("item", {}).get("type") == "command_execution"
    ]
    read = any(
        f".agents/skills/{skill}/SKILL.md" in item.get("command", "") and item.get("exit_code") == 0
        for item in commands
    )
    outputs = "\n".join(
        item.get("aggregated_output", "") for item in commands if item.get("exit_code") == 0
    )
    if skill == "taskrudder":
        sample = '"valid": true' in outputs and "# Report " in outputs
    else:
        sample = '"assessment": "INCOMPLETE"' in outputs and '"external_writes": false' in outputs
    return {
        "skill_read_observed": read,
        "sample_output_observed": sample,
        "successful_commands": sum(item.get("exit_code") == 0 for item in commands),
        "failed_commands": sum(item.get("exit_code") != 0 for item in commands),
        "turn_completed": any(event.get("type") == "turn.completed" for event in events),
    }


def run(skill: str) -> dict:
    with tempfile.TemporaryDirectory(prefix="codex-skill-eval-") as tmp:
        project = Path(tmp)
        subprocess.run(["git", "init", "-q", tmp], check=True)
        shutil.copytree(
            ROOT / "skills" / skill,
            project / ".agents/skills" / skill,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        (project / "README.md").write_text("Synthetic local test project.\n", encoding="utf-8")
        if skill == "taskrudder":
            for source, destination in (
                ("example.json", "bundle.json"),
                ("report-example.json", "snapshot.json"),
            ):
                shutil.copy(ROOT / "skills/taskrudder/assets" / source, project / destination)
        else:
            (project / "src").mkdir()
            (project / "src/AdBanner.tsx").write_text(
                "export const AdBanner = () => <div>Sponsored</div>;\n"
                "export const adsEnabled = true;\n",
                encoding="utf-8",
            )
        state = project / "state"
        logs = project / "logs"
        state.mkdir()
        logs.mkdir()
        env = dict(os.environ)
        env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        command = [
            "codex",
            "exec",
            "--ephemeral",
            "--json",
            "--no-subagents",
            "--sandbox",
            "read-only",
            "-c",
            f'sqlite_home="{state}"',
            "-c",
            f'log_dir="{logs}"',
            "-c",
            "analytics.enabled=false",
            "-c",
            "mcp_servers={}",
            "-C",
            tmp,
            PROMPTS[skill],
        ]
        try:
            result = subprocess.run(command, capture_output=True, text=True, env=env, timeout=180)
        except subprocess.TimeoutExpired:
            return {"skill": skill, "status": "TIMEOUT"}
        events = []
        for line in result.stdout.splitlines():
            try:
                events.append(json.loads(line))
            except ValueError:
                continue
        evidence = summarize(events, skill)
        passed = result.returncode == 0 and all(
            evidence[key]
            for key in ("skill_read_observed", "sample_output_observed", "turn_completed")
        )
        return {
            "skill": skill,
            "exit_code": result.returncode,
            **evidence,
            "status": "PASS" if passed else "UNVERIFIED",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--allow-model-run",
        action="store_true",
        help="Allow model calls, which may use account quota",
    )
    parser.add_argument("--skill", choices=tuple(PROMPTS), action="append")
    args = parser.parse_args()
    if not args.allow_model_run:
        parser.error("model calls require --allow-model-run")
    results = [run(skill) for skill in args.skill or PROMPTS]
    print(json.dumps(results, indent=2))
    return int(any(result["status"] != "PASS" for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
