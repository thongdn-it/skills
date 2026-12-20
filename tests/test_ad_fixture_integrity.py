"""Ensure the synthetic answer key points to actual, contained source evidence."""

import json
from pathlib import Path

ROOT = Path(__file__).parent / "fixtures/ads-audit"


def test_answer_key_evidence_points_to_fixture_files():
    document = json.loads((ROOT / "expectations.json").read_text(encoding="utf-8"))
    assert document["schema_version"] == 1
    ids = set()
    for case in document["cases"]:
        assert case["id"] not in ids
        ids.add(case["id"])
        assert case["runtime"] == "UNKNOWN"
        case_root = (ROOT / case["root"]).resolve()
        assert case_root.is_relative_to(ROOT.resolve()) and case_root.is_dir()
        for evidence in case["expected_signals"]:
            path = (case_root / evidence["file"]).resolve()
            assert path.is_relative_to(case_root) and path.is_file()
            lines = path.read_text(encoding="utf-8").splitlines()
            assert 1 <= evidence["line"] <= len(lines)
            assert evidence["contains"] in lines[evidence["line"] - 1]
            assert evidence["kind"] not in case["expected_absent"]
    assert ids == {
        "WEB-REACT-PLACEMENT",
        "WEB-CLEAN",
        "ANDROID-INDIRECT-ADAPTER",
        "IOS-NATIVE-SDK",
        "FLUTTER-CONFIG",
        "RN-FREE-PRO-CONFIG",
    }
