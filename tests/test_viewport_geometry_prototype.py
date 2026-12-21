"""Check clipping, union and overlapping geometry using synthetic coordinates."""

import importlib.util
import random
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "resources/prototypes/ads-audit/viewport_geometry.py"
SPEC = importlib.util.spec_from_file_location("viewport_geometry", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def snapshot(device="desktop_web"):
    return {
        "device": device,
        "viewport": {"width": 100, "height": 100},
        "ads": [
            {"id": "A", "x": 0, "y": 0, "width": 60, "height": 50},
            {"id": "B", "x": 40, "y": 0, "width": 60, "height": 50},
            {"id": "C", "x": 120, "y": 0, "width": 5, "height": 5},
        ],
        "controls": [{"id": "button", "x": 50, "y": 40, "width": 20, "height": 20}],
    }


@pytest.mark.parametrize("device", ["desktop_web", "mobile_web", "app"])
def test_overlapping_ads_are_counted_once_and_offscreen_is_excluded(device):
    result = MODULE.measure(snapshot(device))
    assert result["ad_union_area_px2"] == 5000
    assert result["ad_coverage_percent"] == "50.000000"
    assert result["ad_control_overlap_union_px2"] == 200
    assert result["visible_ad_count"] == 2 and result["offscreen_ads"] == 1
    assert result["assessment"] == "NOT_ASSESSED"
    assert result["recommendation"] == "NOT_CALCULATED"


def test_partial_clipping_and_observed_empty_set():
    data = {
        "device": "mobile_web",
        "viewport": {"width": 10, "height": 10},
        "ads": [{"id": "A", "x": -5, "y": -3, "width": 8, "height": 8}],
        "controls": [],
    }
    result = MODULE.measure(data)
    assert result["ad_union_area_px2"] == 15
    data["ads"] = []
    assert MODULE.measure(data)["ad_coverage_percent"] == "0.000000"


def test_union_matches_independent_pixel_enumeration():
    rng = random.Random(145)
    for _ in range(200):
        rectangles = []
        pixels = set()
        for _ in range(rng.randrange(8)):
            x1, x2 = sorted(rng.sample(range(8), 2))
            y1, y2 = sorted(rng.sample(range(8), 2))
            rectangles.append((x1, y1, x2, y2))
            pixels.update((x, y) for x in range(x1, x2) for y in range(y1, y2))
        assert MODULE.union_area(rectangles) == len(pixels)


def test_missing_data_invalid_dimensions_and_duplicate_ids_are_not_zero():
    data = snapshot()
    del data["ads"]
    with pytest.raises(ValueError):
        MODULE.measure(data)
    data = snapshot()
    data["viewport"]["width"] = 0
    with pytest.raises(ValueError):
        MODULE.measure(data)
    data = snapshot()
    data["ads"][0]["width"] = True
    with pytest.raises(ValueError):
        MODULE.measure(data)
    data = snapshot()
    data["controls"][0]["id"] = "A"
    with pytest.raises(ValueError):
        MODULE.measure(data)


def test_duplicate_keys_are_rejected_without_echoing_input(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"private":"SECRET_NEVER_ECHO","private":"other"}')
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 2
    assert "SECRET_NEVER_ECHO" not in result.stdout + result.stderr
