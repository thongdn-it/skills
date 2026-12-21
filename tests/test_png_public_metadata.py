"""Exercise PNG metadata checks without exposing embedded values."""

import json
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "tools/check_public_files.py"
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def image(*metadata):
    header = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    return (
        SIGNATURE
        + chunk(b"IHDR", header)
        + b"".join(chunk(kind, data) for kind, data in metadata)
        + chunk(b"IDAT", zlib.compress(b"\0\0\0\0"))
        + chunk(b"IEND", b"")
    )


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)


def check(root, *args):
    result = subprocess.run([sys.executable, str(CHECK), *args], cwd=root,
                            capture_output=True, text=True)
    return result, json.loads(result.stdout)


def test_png_text_and_compressed_metadata_are_checked(tmp_path):
    git(tmp_path, "init", "-q")
    secret = "gh" + "p_" + "A" * 36
    path = tmp_path / "asset.png"
    path.write_bytes(image(
        (b"tEXt", b"Author\0" + secret.encode()),
        (b"zTXt", b"Comment\0\0" + zlib.compress(secret.encode())),
        (b"iTXt", b"Comment\0\1\0en\0\0" + zlib.compress(secret.encode())),
        (b"eXIf", b"opaque"),
    ))
    git(tmp_path, "add", "asset.png")
    path.write_bytes(image())
    result, data = check(tmp_path, "--staged")
    assert result.returncode == 1
    assert secret not in result.stdout + result.stderr
    assert [f["chunk"] for f in data["findings"]] == ["tEXt", "zTXt", "iTXt"]
    assert data["skipped"] == [{"file": "asset.png", "reason": "png_ancillary_review:eXIf"}]
    result, data = check(tmp_path)
    assert result.returncode == 0
    assert data["inspected_png"] == [{"file": "asset.png", "dimensions": [1, 1]}]


def test_invalid_and_oversized_compressed_png_metadata_fail_closed(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "bad.png").write_bytes(image()[:-1])
    (tmp_path / "large.png").write_bytes(image(
        (b"zTXt", b"Comment\0\0" + zlib.compress(b"x" * 1_000_001))
    ))
    git(tmp_path, "add", ".")
    result, data = check(tmp_path)
    assert result.returncode == 1
    assert [f["kind"] for f in data["findings"]] == ["invalid_png", "invalid_png"]
