"""Exercise the distributed viewport tool with user-supplied snapshots."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/ads-audit/scripts/viewport_geometry.py"
RENDERER = ROOT / "skills/ads-audit/scripts/render_report.py"


@pytest.mark.parametrize("device", ["desktop_web", "mobile_web", "app"])
def test_packaged_snapshot(tmp_path, device):
    snapshot = {
        "device": device,
        "viewport": {"width": 100, "height": 100},
        "ads": [
            {"id": "A", "x": 0, "y": 0, "width": 60, "height": 50},
            {"id": "B", "x": 40, "y": 0, "width": 60, "height": 50},
            {"id": "C", "x": 120, "y": 0, "width": 5, "height": 5},
        ],
        "controls": [{"id": "button", "x": 50, "y": 40, "width": 20, "height": 20}],
    }
    path = tmp_path / "snapshot.json"
    path.write_text(json.dumps(snapshot), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    measured = json.loads(result.stdout)
    assert measured["device"] == device
    assert measured["ad_union_area_px2"] == 5000
    assert measured["ad_control_overlap_union_px2"] == 200
    assert measured["offscreen_ads"] == 1
    assert measured["assessment"] == "NOT_ASSESSED"
    assert measured["recommendation"] == "NOT_CALCULATED"


def test_renderer_without_optional_dependency():
    report = ROOT / "skills/ads-audit/assets/report-example.json"
    result = subprocess.run(
        [sys.executable, "-S", str(RENDERER), str(report)], capture_output=True, text=True
    )
    assert result.returncode == 2
    assert "pip install" in result.stderr
    assert "Traceback" not in result.stderr
