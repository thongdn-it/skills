"""Static scans must not block on named pipes or other special files."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts"


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="named pipes unavailable")
def test_scanners_skip_named_pipes(tmp_path):
    os.mkfifo(tmp_path / "package.json")
    os.mkfifo(tmp_path / "banner.js")
    (tmp_path / "app.ts").write_text("const adUnitId = 'synthetic';\n", encoding="utf-8")

    for script, filename in (("detect_platforms.py", "package.json"),
                             ("scan_signals.py", "banner.js")):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / script), str(tmp_path)],
            capture_output=True, text=True, timeout=5, check=True,
        )
        report = json.loads(result.stdout)
        assert f"Skipped non-regular file: {filename}" in report["warnings"]
        if script == "scan_signals.py":
            assert any(signal["file"] == "app.ts" for signal in report["signals"])


def test_source_reader_enforces_byte_limit(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    from source_reader import SourceSkipped, read_source

    source = tmp_path / "source.js"
    source.write_text("éé", encoding="utf-8")
    assert read_source(source, 4) == "éé"
    with pytest.raises(SourceSkipped, match="oversized"):
        read_source(source, 3)
