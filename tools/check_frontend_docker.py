"""Build and test the frontend image locally without pushing it."""

import subprocess
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/frontend"


def docker(*args: str) -> str:
    return subprocess.check_output(["docker", *args], text=True, cwd=ROOT).strip()


def get_status(url: str) -> int:
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        return exc.code


def wait_for(url: str, status: int) -> None:
    deadline = time.monotonic() + 60
    while time.monotonic() < deadline:
        try:
            if get_status(url) == status:
                return
        except OSError:
            pass
        time.sleep(0.5)
    raise RuntimeError(f"Expected HTTP {status} from local container")


def main() -> None:
    changed = subprocess.check_output(
        ["git", "status", "--porcelain", "--", str(FIXTURE.relative_to(ROOT))],
        cwd=ROOT, text=True,
    )
    if changed:
        raise RuntimeError("Commit fixture changes before building a SHA tagged image")
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    tag = f"frontend-fixture:{sha}"
    subprocess.run(["docker", "build", "--tag", tag, str(FIXTURE)], cwd=ROOT, check=True)
    digest = docker("image", "inspect", "--format", "{{.Id}}", tag)
    print(f"Image {tag} {digest}", flush=True)
    for enabled in (True, False):
        name = "frontend-check-" + uuid.uuid4().hex
        args = [
            "run", "--detach", "--name", name, "--publish", "127.0.0.1::3000",
            "--health-interval=1s", "--health-timeout=3s",
        ]
        if enabled:
            args.extend(["--env", "FIXTURE_ENABLED=true"])
        args.append(tag)
        docker(*args)
        try:
            address = docker("port", name, "3000/tcp").splitlines()[0]
            url = "http://" + address
            expected = 200 if enabled else 503
            wait_for(url + "/api/health", expected)
            wait_for(url + "/api/items?q=pear", expected)
            subprocess.run(
                ["node", str(FIXTURE / "staging-check.mjs"), url,
                 "enabled" if enabled else "missing"],
                check=True, cwd=FIXTURE, timeout=45,
            )
            user = docker("exec", name, "node", "-p", "process.getuid()")
            assert user != "0", "Container must run as a non root user"
            docker(
                "exec", name, "node", "-e",
                "const fs=require('fs');for(const p of ['/app/.env','/app/.env.local','/app/.git'])"
                "if(fs.existsSync(p))process.exit(1)",
            )
            docker("restart", name)
            address = docker("port", name, "3000/tcp").splitlines()[0]
            url = "http://" + address
            wait_for(url + "/api/health", expected)
            if enabled:
                deadline = time.monotonic() + 30
                while time.monotonic() < deadline:
                    if docker("inspect", "--format", "{{.State.Health.Status}}", name) == "healthy":
                        break
                    time.sleep(1)
                else:
                    raise RuntimeError("Container health check did not become healthy")
            print(f"{'enabled' if enabled else 'missing configuration'}: PASS", flush=True)
        finally:
            docker("rm", "--force", name)


if __name__ == "__main__":
    main()
