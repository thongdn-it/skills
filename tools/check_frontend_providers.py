"""Exercise local provider runtimes against the built synthetic React fixture."""

import argparse
import contextlib
import json
import os
import shutil
import signal
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "tests/fixtures/frontend"


def available_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def request(url: str) -> tuple[int, bytes]:
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


@contextlib.contextmanager
def server(command: list[str], root: Path, env: dict[str, str], port: int):
    with (root / "runtime.log").open("w+") as log:
        process = subprocess.Popen(
            command, cwd=root, env=env, stdout=log, stderr=subprocess.STDOUT,
            start_new_session=True,
        )
        try:
            deadline = time.monotonic() + 120
            while time.monotonic() < deadline and process.poll() is None:
                try:
                    if request(f"http://127.0.0.1:{port}/")[0] == 200:
                        yield f"http://127.0.0.1:{port}"
                        return
                except OSError:
                    pass
                time.sleep(0.5)
            log.seek(0)
            raise RuntimeError("Runtime did not start:\n" + log.read()[-2000:])
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()


def run(provider: str, enabled: bool, base: Path) -> None:
    root = base / (provider + ("-enabled" if enabled else "-missing"))
    root.mkdir()
    home = root / "home"
    home.mkdir()
    shutil.copytree(ROOT / "apps/react/dist", root / "public")
    shutil.copytree(ROOT / "shared", root / "shared")
    env = {
        "PATH": os.environ["PATH"], "HOME": str(home), "CI": "1", "NO_COLOR": "1",
        "WRANGLER_SEND_METRICS": "false", "VERCEL_TELEMETRY_DISABLED": "1",
        "npm_config_cache": os.environ.get("npm_config_cache", os.path.expanduser("~/.npm")),
        "npm_config_legacy_peer_deps": "true",
    }
    port = available_port()
    wrangler = str(ROOT / "node_modules/.bin/wrangler")
    if provider == "pages":
        shutil.copytree(ROOT / "functions", root / "functions")
        command = [
            wrangler, "pages", "dev", "public", "--ip", "127.0.0.1", "--port", str(port),
            "--persist-to", str(root / "state"),
        ]
        if enabled:
            command.extend(["--binding", "FIXTURE_ENABLED=true"])
    elif provider == "workers":
        shutil.copytree(ROOT / "workers", root / "workers")
        config = json.loads((ROOT / "wrangler.worker.jsonc").read_text())
        if not enabled:
            config.pop("vars")
        (root / "wrangler.json").write_text(json.dumps(config))
        command = [
            wrangler, "dev", "--local", "--ip", "127.0.0.1", "--port", str(port),
            "--config", "wrangler.json", "--persist-to", str(root / "state"),
        ]
    else:
        vercel = shutil.which("vercel")
        if not vercel:
            raise RuntimeError("Vercel CLI is required for the Vercel local check")
        shutil.copytree(ROOT / "api", root / "api")
        shutil.copy(ROOT / "vercel.json", root / "vercel.json")
        (root / "package.json").write_text(json.dumps({
            "name": "frontend-local", "private": True, "scripts": {"build": "echo static"},
        }))
        if enabled:
            env["FIXTURE_ENABLED"] = "true"
        command = [
            vercel, "dev", "--local", "--yes", "--listen", f"127.0.0.1:{port}",
            "--global-config", str(root / "config"),
        ]

    with server(command, root, env, port) as url:
        status, html = request(url + "/directory")
        assert status == 200 and b"Fruit directory" in html, (provider, status)
        status, body = request(url + "/api/items?q=pear")
        if enabled:
            assert status == 200 and json.loads(body) == [{"id": 2, "name": "Pear"}], (
                provider, status, body[:200],
            )
            status, body = request(url + "/api/items?q=missing")
            assert status == 200 and json.loads(body) == [], (provider, status)
        else:
            assert status == 503, (provider, status, body[:200])
        subprocess.run(
            ["node", str(ROOT / "staging-check.mjs"), url, "enabled" if enabled else "missing"],
            check=True, timeout=45,
        )
    print(f"{provider}: {'enabled' if enabled else 'missing configuration'} PASS")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--provider", choices=["pages", "workers", "cloudflare", "vercel", "all"], default="all",
    )
    args = parser.parse_args()
    if args.provider == "all":
        providers = ["pages", "workers", "vercel"]
    elif args.provider == "cloudflare":
        providers = ["pages", "workers"]
    else:
        providers = [args.provider]
    with tempfile.TemporaryDirectory(prefix="frontend-providers-") as temp:
        for provider in providers:
            for enabled in (True, False):
                run(provider, enabled, Path(temp))


if __name__ == "__main__":
    main()
