"""Reject stale or incomplete policy files inside an Ads Audit archive."""

import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MEMBER = "ads-audit/references/policies/vietnam-review.md"


@pytest.mark.parametrize("change", ["stale", "missing"])
def test_archive_policy_parity_rejects_changed_members(tmp_path, change):
    archive = tmp_path / "candidate.zip"
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/package_skill.py"),
            "--skill",
            "ads-audit",
            "--output",
            str(archive),
        ],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    modified = tmp_path / "modified.zip"
    with zipfile.ZipFile(archive) as source, zipfile.ZipFile(modified, "w") as target:
        assert MEMBER in source.namelist()
        for item in source.infolist():
            if item.filename == MEMBER:
                if change == "missing":
                    continue
                content = b"stale policy"
            else:
                content = source.read(item.filename)
            target.writestr(item, content)
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/check_ads_package.py"), str(modified)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    expected = "Archived policy differs" if change == "stale" else "Missing archived policy"
    assert expected in result.stderr
