"""Tests for the td-skills registry, install-status scanner, and audit router."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/td-skills/scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import td_skills  # noqa: E402


def test_td_skills_catalog_matches_frontend_sources():
    entries = td_skills.load_catalog_entries(ROOT / "catalog/frontend-sources.json")
    names = {e["name"] for e in entries}
    assert {"frontend", "td-skills", "ads-audit", "taskrudder"}.issubset(names)
    assert {"web-quality-audit", "ai-seo", "schema", "aso", "motion-framer", "gsap-core"}.issubset(
        names
    )
    assert (SCRIPTS / "frontend-sources.json").read_bytes() == (
        ROOT / "catalog/frontend-sources.json"
    ).read_bytes()


def test_install_status_synthetic_paths(tmp_path: Path):
    home = tmp_path / "home"
    project = tmp_path / "app"
    home.mkdir()
    project.mkdir()

    # Project-local installed skill
    local_seo = project / ".agents/skills/seo-audit"
    local_seo.mkdir(parents=True)
    (local_seo / "SKILL.md").write_text("---\nname: seo-audit\n---\n", encoding="utf-8")

    # Global installed skill with matching manifest provenance
    global_perf = home / ".agents/skills/web-perf"
    global_perf.mkdir(parents=True)
    (global_perf / "SKILL.md").write_text("---\nname: web-perf\n---\n", encoding="utf-8")

    # Global skill with mismatched commit in manifest
    global_ads = home / ".agents/skills/ads-audit"
    global_ads.mkdir(parents=True)
    (global_ads / "SKILL.md").write_text("---\nname: ads-audit\n---\n", encoding="utf-8")

    manifest_dir = home / ".agents"
    manifest_dir.mkdir(parents=True, exist_ok=True)
    entries = td_skills.load_catalog_entries(ROOT / "catalog/frontend-sources.json")
    by_name = {e["name"]: e for e in entries}
    (manifest_dir / "frontend-skills-sources.json").write_text(
        json.dumps(
            {
                "web-perf": {"installer": "skills@1.11.0", "source": by_name["web-perf"]["url"]},
                "ads-audit": {
                    "installer": "skills@1.11.0",
                    "source": "https://github.com/thongdn-it/skills/tree/0000000000000000000000000000000000000000/skills",
                },
            }
        ),
        encoding="utf-8",
    )

    report = td_skills.inspect_install_status(
        entries, project=project, home=home, agents=["codex", "antigravity"]
    )
    status_by_name = {s["name"]: s for s in report["skills"]}
    assert status_by_name["seo-audit"]["status"] == "installed"
    assert any(loc.startswith("project:") for loc in status_by_name["seo-audit"]["locations"])
    assert status_by_name["web-perf"]["status"] == "installed"
    assert any(loc.startswith("global:") for loc in status_by_name["web-perf"]["locations"])
    assert status_by_name["ads-audit"]["status"] == "source/version mismatch"
    assert status_by_name["web-quality-audit"]["status"] == "not installed"


def test_install_status_unknown_for_unsupported_agent(tmp_path: Path):
    home = tmp_path / "home"
    project = tmp_path / "app"
    home.mkdir()
    project.mkdir()
    entries = td_skills.load_catalog_entries(ROOT / "catalog/frontend-sources.json")
    report = td_skills.inspect_install_status(
        entries, project=project, home=home, agents=["unknown-agent"]
    )
    assert any("Unsupported agent scope" in w for w in report["warnings"])
    assert all(s["status"] == "unknown/unverified" for s in report["skills"])


def test_router_ambiguous_specific_and_mobile_aso(tmp_path: Path):
    web_app = tmp_path / "web"
    web_app.mkdir()
    (web_app / "package.json").write_text(
        json.dumps({"dependencies": {"next": "15.0.0", "react": "19.0.0"}}),
        encoding="utf-8",
    )

    ambiguous = td_skills.route_request(
        "check performance của website này", project=web_app
    )
    assert ambiguous["needs_clarification"] is True
    assert ambiguous["intent"] == "audit-ambiguous"
    assert len(ambiguous["choices"]) >= 6

    seo_ai = td_skills.route_request("audit SEO và AI search schema", project=web_app)
    assert seo_ai["needs_clarification"] is False
    assert set(["seo-audit", "ai-seo", "schema"]).issubset(seo_ai["recommended_skills"])

    anim = td_skills.route_request("animate hero with gsap scrolltrigger", project=web_app)
    assert "gsap-core" in anim["recommended_skills"]
    assert "gsap-react" in anim["recommended_skills"]
    assert "gsap-scrolltrigger" in anim["recommended_skills"]
    assert any("prefers-reduced-motion" in p for p in anim["prerequisites"])

    mobile_app = tmp_path / "mobile"
    mobile_app.mkdir()
    (mobile_app / "package.json").write_text(
        json.dumps({"dependencies": {"expo": "52.0.0", "react-native": "0.76.0"}}),
        encoding="utf-8",
    )
    aso_missing = td_skills.route_request("audit app này", project=mobile_app)
    assert aso_missing["needs_clarification"] is True
    assert aso_missing["choices"] == ["iOS", "Android", "Both"]
    assert "aso" in aso_missing["recommended_skills"]
    assert "react-native-best-practices" in aso_missing["runtime_skills"]

    aso_ios = td_skills.route_request("audit ASO app store iOS", project=mobile_app)
    assert aso_ios["needs_clarification"] is False
    assert aso_ios["stores"] == ["ios"]
    assert any("asc --read-only" in p for p in aso_ios["prerequisites"])


def test_td_skills_standalone_archive_rehearsal(tmp_path: Path):
    import shutil
    import subprocess

    standalone = tmp_path / "td-skills"
    shutil.copytree(ROOT / "skills/td-skills", standalone)
    project = tmp_path / "sample-app"
    home = tmp_path / "sample-home"
    project.mkdir()
    home.mkdir()
    (project / "package.json").write_text(
        json.dumps({"dependencies": {"react": "19.0.0", "next": "15.0.0"}}),
        encoding="utf-8",
    )

    listed = subprocess.run(
        [
            sys.executable,
            str(standalone / "scripts/td_skills.py"),
            "list",
            "--project",
            str(project),
            "--home",
            str(home),
            "--json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    list_data = json.loads(listed.stdout)
    assert any(s["name"] == "web-quality-audit" for s in list_data["skills"])
    assert all(s["status"] == "not installed" for s in list_data["skills"])

    routed = subprocess.run(
        [
            sys.executable,
            str(standalone / "scripts/td_skills.py"),
            "route",
            "--project",
            str(project),
            "--query",
            "check performance của website này",
            "--json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    route_data = json.loads(routed.stdout)
    assert route_data["needs_clarification"] is True
    assert route_data["intent"] == "audit-ambiguous"
