"""Check tracked or staged text files for common private-data patterns."""
import argparse
import json
import re
import subprocess
import sys
import zlib
from pathlib import Path

from png_metadata import inspect_png

PATTERNS = {
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "github_token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "local_home_path": re.compile(
        r"(?:/" r"Users/[^/\s]+/|/" r"home/[^/\s]+/|[A-Za-z]:\\Users\\[^\\\s]+\\)"
    ),
}
MAX_BYTES = 5_000_000


def git(root: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=root, capture_output=True, check=True
    ).stdout


def check(root: Path, staged: bool = False) -> dict:
    if staged:
        raw = git(root, "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")
    else:
        raw = git(root, "ls-files", "-z")
    paths = [p.decode("utf-8", errors="surrogateescape") for p in raw.split(b"\0") if p]
    findings = []
    skipped = []
    inspected_png = []
    for name in paths:
        path = root / name
        if staged:
            data = git(root, "show", f":{name}")
        else:
            if path.is_symlink() or not path.is_file():
                skipped.append({"file": name, "reason": "missing_or_symlink"})
                continue
            if path.stat().st_size > MAX_BYTES:
                skipped.append({"file": name, "reason": "oversized"})
                continue
            data = path.read_bytes()
        if len(data) <= MAX_BYTES and Path(name).suffix.lower() == ".png":
            try:
                image = inspect_png(data)
            except (ValueError, UnicodeError, zlib.error):
                findings.append({"file": name, "kind": "invalid_png"})
                continue
            inspected_png.append({"file": name, "dimensions": image["dimensions"]})
            for chunk, text in image["text"]:
                for kind, pattern in PATTERNS.items():
                    if pattern.search(text):
                        findings.append({"file": name, "chunk": chunk, "kind": kind})
            for chunk in image["opaque"]:
                skipped.append({"file": name, "reason": "png_ancillary_review:" + chunk})
            continue
        if len(data) > MAX_BYTES or b"\0" in data:
            skipped.append({"file": name, "reason": "oversized_or_binary"})
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append({"file": name, "reason": "non_utf8"})
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for kind, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append({"file": name, "line": number, "kind": kind})
    return {"findings": findings, "skipped": skipped, "inspected_png": inspected_png,
            "files_considered": len(paths)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="inspect the Git index")
    args = parser.parse_args()
    try:
        result = check(Path.cwd(), args.staged)
    except (OSError, subprocess.CalledProcessError):
        print("Could not inspect Git files.", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 1 if result["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
