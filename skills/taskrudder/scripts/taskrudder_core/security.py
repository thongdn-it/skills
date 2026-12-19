"""Scan distributable text for common secrets and private workspace URLs."""

import re
from pathlib import Path

PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b"),
    "API key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "JWT": re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
    "email address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "bearer token": re.compile(r"(?i)bearer\s+[A-Za-z0-9._~+/-]{16,}=*"),
    "workspace URL": re.compile(r"https?://[a-z0-9-]+\.atlassian\.net", re.I),
}
PRIVATE_NAMES = {".env", "workspace.toml", "auth.json", "credentials.json"}


def scan_file(path: Path) -> list[str]:
    if (
        path.name in PRIVATE_NAMES
        or ".private." in path.name
        or ".taskrudder" in path.parts
    ):
        return ["private file"]
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeError:
        return ["unexpected binary"]
    return [name for name, pattern in PATTERNS.items() if pattern.search(content)]
