"""Compare the prototype's static evidence with synthetic ground truth."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent / "fixtures/ads-audit"
SCRIPT = Path(__file__).resolve().parents[1] / "resources/prototypes/ads-audit/scan_signals.py"


def run(path):
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )


def test_all_curated_fixture_evidence_and_negative_controls():
    cases = json.loads((ROOT / "expectations.json").read_text(encoding="utf-8"))["cases"]
    for case in cases:
        result = run(ROOT / case["root"])
        assert result.returncode == 0, result.stderr
        output = json.loads(result.stdout)
        actual = {(s["kind"], s["file"], s["line"]) for s in output["signals"]}
        expected = {(s["kind"], s["file"], s["line"]) for s in case["expected_signals"]}
        assert actual == expected, case["id"]
        assert not ({signal[0] for signal in actual} & set(case["expected_absent"]))
        assert output["runtime"] == output["policy_compliance"] == "UNKNOWN"


def test_source_values_are_not_echoed_and_comments_are_not_evidence(tmp_path):
    secret = "SECRET_PLACEHOLDER_NEVER_ECHO"
    (tmp_path / "app.ts").write_text(
        f'// adsbygoogle {secret}\nconst adUnitId = "{secret}";\n', encoding="utf-8"
    )
    result = run(tmp_path)
    assert result.returncode == 0
    assert secret not in result.stdout + result.stderr
    assert json.loads(result.stdout)["signals"] == [
        {"kind": "placement_hint", "file": "app.ts", "line": 2}
    ]


def test_does_not_follow_symlinks_or_read_dependency_directories(tmp_path):
    outside = tmp_path / "outside.ts"
    outside.write_text("const ads_enabled = true;\n")
    root = tmp_path / "project"
    root.mkdir()
    (root / "linked.ts").symlink_to(outside)
    external = root / "node_modules" / "lib"
    external.mkdir(parents=True)
    (external / "ads.ts").write_text("const ads_enabled = true;\n")
    output = json.loads(run(root).stdout)
    assert output["signals"] == []
    assert any("Skipped symlink" in warning for warning in output["warnings"])


def test_non_directory_is_error(tmp_path):
    assert run(tmp_path / "absent").returncode == 2


def test_standalone_multiline_comment_does_not_create_signal(tmp_path):
    (tmp_path / "comment.ts").write_text("/*\nads_enabled = true;\n*/\nconst address = 'x';\n")
    result = run(tmp_path)
    assert result.returncode == 0
    assert json.loads(result.stdout)["signals"] == []


def test_code_after_standalone_block_comment_is_not_skipped(tmp_path):
    (tmp_path / "code.ts").write_text("/* note\ncomment */ const ads_enabled = true;\n")
    output = json.loads(run(tmp_path).stdout)
    assert output["signals"] == [{"kind": "dynamic_flag", "file": "code.ts", "line": 2}]
