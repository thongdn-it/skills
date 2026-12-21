"""Check Codex skill discovery in isolated temporary repositories without a model run."""

import argparse
import json
import queue
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", choices=("taskrudder", "ads-audit"), default="taskrudder")
    name = parser.parse_args().skill
    version = subprocess.run(
        ["codex", "--version"], capture_output=True, text=True, check=True
    ).stdout.strip()
    with tempfile.TemporaryDirectory(prefix="taskrudder-host-eval-") as temp:
        base = Path(temp)
        positive, negative = base / "positive", base / "negative"
        for repo in (positive, negative):
            repo.mkdir()
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
        skill = positive / ".agents/skills" / name
        shutil.copytree(ROOT / "skills" / name, skill)
        (base / "state").mkdir()
        (base / "logs").mkdir()
        process = subprocess.Popen(
            [
                "codex",
                "-c",
                f'sqlite_home="{base / "state"}"',
                "-c",
                f'log_dir="{base / "logs"}"',
                "-c",
                "analytics.enabled=false",
                "-c",
                "mcp_servers={}",
                "app-server",
                "--stdio",
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            bufsize=1,
        )
        messages = queue.Queue()

        def read():
            for line in process.stdout:
                messages.put(line)
            messages.put(None)

        threading.Thread(target=read, daemon=True).start()

        def send(message):
            process.stdin.write(json.dumps(message) + "\n")
            process.stdin.flush()

        def request(number, method, params):
            send({"id": number, "method": method, "params": params})
            while True:
                line = messages.get(timeout=30)
                if line is None:
                    raise RuntimeError("Codex app-server exited before responding")
                message = json.loads(line)
                if message.get("id") == number:
                    if "error" in message:
                        raise RuntimeError(message["error"])
                    return message["result"]

        try:
            request(1, "initialize", {"clientInfo": {"name": "taskrudder-eval", "version": "1"}})
            send({"method": "initialized", "params": {}})
            result = request(
                2, "skills/list", {"cwds": [str(positive), str(negative)], "forceReload": True}
            )
            entries = {entry["cwd"]: entry for entry in result["data"]}
            found = any(
                s["name"] == name
                and s["enabled"]
                and Path(s["path"]).resolve() == (skill / "SKILL.md").resolve()
                for s in entries[str(positive)]["skills"]
            )
            absent = not any(
                Path(s["path"]).resolve().is_relative_to(negative) and s["name"] == name
                for s in entries[str(negative)]["skills"]
            )
            errors = sum(len(entry["errors"]) for entry in entries.values())
            print(
                json.dumps(
                    {
                        "version": version,
                        "skill": name,
                        "positive_discovery": found,
                        "negative_discovery": absent,
                        "host_errors": errors,
                    }
                )
            )
            return int(not (found and absent and not errors))
        finally:
            process.terminate()
            process.wait(timeout=10)


if __name__ == "__main__":
    raise SystemExit(main())
