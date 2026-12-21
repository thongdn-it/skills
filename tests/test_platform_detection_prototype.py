"""Exercise platform hints against synthetic manifests and privacy boundaries."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "resources/prototypes/ads-audit/detect_platforms.py"


def run(root):
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True, check=False
    )


@pytest.mark.parametrize(
    ("dependency", "expected"),
    [
        ("react", "React"),
        ("next", "Next.js"),
        ("vue", "Vue"),
        ("nuxt", "Nuxt"),
        ("react-native", "React Native"),
        ("expo", "Expo"),
        ("vite-plugin-pwa", "PWA"),
    ],
)
def test_javascript_frameworks_from_manifest(tmp_path, dependency, expected):
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {dependency: "0.0.0-test"}}))
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    output = json.loads(result.stdout)
    assert expected in {signal["framework"] for signal in output["signals"]}
    assert all(
        signal["file"] == "package.json" and signal["line"] == 1 for signal in output["signals"]
    )


def test_pwa_flutter_and_native_platforms_in_monorepo(tmp_path):
    (tmp_path / "manifest.webmanifest").write_text('{"start_url": "/", "display": "standalone"}')
    (tmp_path / "pubspec.yaml").write_text(
        "name: example\ndependencies:\n  flutter:\n    sdk: flutter\n"
    )
    (tmp_path / "AndroidManifest.xml").write_text(
        '<manifest xmlns:android="http://schemas.android.com/apk/res/android" />'
    )
    (tmp_path / "Podfile").write_text("platform :ios, '15.0'\n")
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert {signal["framework"] for signal in json.loads(result.stdout)["signals"]} == {
        "PWA",
        "Flutter",
        "Android native",
        "iOS native",
    }


def test_non_project_and_manifest_content_are_not_exposed(tmp_path):
    secret = "PRIVATE_VALUE_MUST_NOT_APPEAR"
    (tmp_path / "package.json").write_text(json.dumps({"description": secret, "dependencies": {}}))
    (tmp_path / "notes.txt").write_text(secret)
    output = run(tmp_path)
    assert output.returncode == 0
    assert secret not in output.stdout + output.stderr
    result = json.loads(output.stdout)
    assert result["signals"] == []
    assert {"market", "audience_age", "free_or_pro_tier", "remote_config_values"} <= set(
        result["unknowns"]
    )


def test_skips_symlinks_and_dependency_directories(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    outside = tmp_path / "package.json"
    outside.write_text('{"dependencies":{"next":"test"}}')
    (project / "package.json").symlink_to(outside)
    node_modules = project / "node_modules" / "external"
    node_modules.mkdir(parents=True)
    (node_modules / "package.json").write_text('{"dependencies":{"react":"test"}}')
    output = json.loads(run(project).stdout)
    assert output["signals"] == []
    assert any("Skipped symlink" in warning for warning in output["warnings"])


def test_invalid_json_and_missing_directory_are_explicit(tmp_path):
    (tmp_path / "package.json").write_text('{"dependencies":')
    result = run(tmp_path)
    assert result.returncode == 0
    assert json.loads(result.stdout)["warnings"]
    assert run(tmp_path / "missing").returncode == 2
