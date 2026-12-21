"""Check the draft installation examples and the runnable synthetic demo."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "resources/marketing"


def test_tvt_python_demo_runs_read_only(tmp_path):
    article = (DRAFTS / "tvt-introduction-vi.md").read_text()
    blocks = re.findall(r"```python\n(.*?)\n```", article, re.S)
    assert len(blocks) == 1
    skill = tmp_path / ".agents/skills/ads-audit"
    shutil.copytree(ROOT / "skills/ads-audit", skill, ignore=shutil.ignore_patterns("__pycache__"))
    result = subprocess.run(
        [sys.executable, "-c", blocks[0]], cwd=tmp_path, capture_output=True, text=True, check=True
    )
    report = json.loads(result.stdout)
    assert report["assessment"] == "INCOMPLETE"
    assert report["compliance"] == "UNKNOWN"
    assert report["external_writes"] is False
    assert any(hint["kind"] == "placement_hint" for hint in report["hints"])


def test_drafts_link_released_versions_and_cover_channels():
    article = (DRAFTS / "tvt-introduction-vi.md").read_text()
    social = (DRAFTS / "social-posts.md").read_text()
    for draft in (article, social):
        assert "tree/taskrudder-v0.2.0" in draft
        assert "tree/ads-audit-v1.0.0" in draft
    for channel in ("Facebook", "LinkedIn", "X", "Reddit", "Dev.to"):
        assert f"## {channel} — English" in social
    x_copy = social.split("## X — English", 1)[1].split("## Reddit", 1)[0].strip()
    assert len(x_copy) <= 280
