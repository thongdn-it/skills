"""Exercise private-data checks against synthetic Git indexes."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "check_public_files.py"


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)


def scan(root, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], cwd=root, capture_output=True, text=True
    )


def test_staged_content_is_checked_without_echoing_secrets(tmp_path):
    git(tmp_path, "init", "-q")
    secret = "gh" + "p_" + "A" * 36
    path = tmp_path / "example.txt"
    path.write_text("safe\n" + secret)
    git(tmp_path, "add", "example.txt")
    path.write_text("safe working tree\n")

    result = scan(tmp_path, "--staged")
    assert result.returncode == 1
    assert secret not in result.stdout + result.stderr
    assert json.loads(result.stdout)["findings"] == [
        {"file": "example.txt", "line": 2, "kind": "github_token"}
    ]
    assert scan(tmp_path).returncode == 0


def test_home_paths_and_private_keys_are_reported(tmp_path):
    git(tmp_path, "init", "-q")
    path = tmp_path / "notes.txt"
    path.write_text(
        "/Users/" + "example/project\n"
        + "C:" + "\\Users\\example\\project\n"
        + "-----BEGIN " + "PRIVATE KEY-----\n"
    )
    (tmp_path / "image.bin").write_bytes(b"\0binary")
    git(tmp_path, "add", ".")
    result = scan(tmp_path)
    assert result.returncode == 1
    data = json.loads(result.stdout)
    assert [f["kind"] for f in data["findings"]] == [
        "local_home_path", "local_home_path", "private_key"
    ]
    assert data["skipped"] == [{"file": "image.bin", "reason": "oversized_or_binary"}]


def test_skill_license_notices_match_root():
    notice = (ROOT / "LICENSE").read_bytes()
    assert b"MIT License" in notice
    assert b"Copyright (c)" in notice
    for skill in ("taskrudder", "ads-audit"):
        assert (ROOT / "skills" / skill / "LICENSE").read_bytes() == notice
