"""Check a published GitHub ref with the skills CLI in temporary homes."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ["npx", "--offline", "--yes", "skills@1.11.0"]
CASES = (
    ("task-project", "-p", ("taskrudder",)),
    ("ads-project", "-p", ("ads-audit",)),
    ("both-project", "-p", ("taskrudder", "ads-audit")),
    ("both-global", "-g", ("taskrudder", "ads-audit")),
)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def run(repo: str, ref: str, tag_source: bool = False) -> dict:
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("Expected owner/repository")
    if tag_source and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", ref):
        raise ValueError("Expected a simple tag name")
    target = f"refs/tags/{ref}" if tag_source else ref
    sha = git("rev-parse", "--verify", f"{target}^{{commit}}").decode().strip()
    url = f"https://github.com/{repo}/tree/{ref}" if tag_source else (
        f"https://github.com/{repo}/tree/{sha}/skills"
    )
    cache = os.path.expanduser("~/.npm")
    results = []
    with tempfile.TemporaryDirectory(prefix="skills-install-matrix-") as tmp:
        for name, scope, skills in CASES:
            home = Path(tmp) / name / "home"
            project = Path(tmp) / name / "project"
            home.mkdir(parents=True)
            project.mkdir()
            env = {
                "PATH": os.environ["PATH"],
                "HOME": str(home),
                "XDG_CONFIG_HOME": str(home / "config"),
                "CODEX_HOME": str(home / "codex"),
                "npm_config_cache": cache,
                "CI": "1",
                "DISABLE_TELEMETRY": "1",
                "GIT_TERMINAL_PROMPT": "0",
            }

            def cli(*args: str, cwd=project, environ=env) -> str:
                result = subprocess.run(
                    [*CLI, *args], cwd=cwd, env=environ, text=True,
                    capture_output=True, timeout=120, check=True,
                )
                return result.stdout + result.stderr

            options = ["--no-config", "--no-telemetry"]
            selection = [arg for skill in skills for arg in ("--skill", skill)]
            cli("add", url, scope, "--agent", "codex", "--copy", "-y", *options, *selection)
            dest = (home if scope == "-g" else project) / ".agents/skills"
            counts = {}
            for skill in skills:
                rows = git("ls-tree", "-rz", sha, "--", f"skills/{skill}").split(b"\0")
                count = 0
                for row in filter(None, rows):
                    meta, path = row.split(b"\t", 1)
                    blob = meta.decode().split()[2]
                    relative = path.decode().removeprefix(f"skills/{skill}/")
                    actual = dest / skill / relative
                    if not actual.is_file() or hashlib.sha256(actual.read_bytes()).digest() != (
                        hashlib.sha256(git("cat-file", "blob", blob)).digest()
                    ):
                        raise ValueError(f"{name}: installed {skill}/{relative} differs")
                    count += 1
                if not count:
                    raise ValueError(f"No tracked files for {skill}")
                counts[skill] = count
            update = cli("update", scope, "-y", *options)
            if "up to date" not in update.lower():
                raise ValueError(f"{name}: update did not report up to date")
            results.append({"case": name, "files_verified": counts, "update_check": "PASS"})
    return {"ref": sha, "cli": "1.11.0", "results": results}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default="thongdn-it/skills")
    parser.add_argument("--ref", default="HEAD", help="Locally available commit already on GitHub")
    parser.add_argument("--tag-source", action="store_true", help="Install from the named tag URL")
    args = parser.parse_args()
    print(json.dumps(run(args.repo, args.ref, args.tag_source), indent=2))


if __name__ == "__main__":
    main()
