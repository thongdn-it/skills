import json
import shutil
from pathlib import Path

import pytest

from tools.install_frontend_skills import (
    classify_platform,
    detect_i18next,
    install,
    load_catalog,
    normalize_frameworks,
    plan,
    resolve_selection,
)


def test_catalog_schema_and_pins():
    catalog = load_catalog()
    assert catalog["installer"] == "skills@1.11.0"
    assert len(catalog["sources"]) >= 18
    for source in catalog["sources"]:
        assert len(source["commit"]) == 40
        assert ".." not in source["path"].split("/")
        assert source["license"]
    # Legacy profile compatibility preserved
    core = plan(catalog, ["core"], ["codex"])
    assert sum(len(names) for _, names in core) == 4
    vercel = plan(catalog, ["vercel"], ["codex"])
    assert [n for _, g in vercel for n in g] == ["deploy-to-vercel"]
    cf = plan(catalog, ["cloudflare"], ["codex"])
    assert len([n for _, g in cf for n in g]) == 3
    aws = plan(catalog, ["aws"], ["codex"])
    assert len([n for _, g in aws for n in g]) == 2
    azure = plan(catalog, ["azure"], ["codex"])
    assert len([n for _, g in azure for n in g]) == 3


def test_profiles_combine_without_duplicates():
    commands = plan(load_catalog(), ["core", "cloudflare", "core"], ["codex"])
    names = [name for _, group in commands for name in group]
    assert len(names) == len(set(names)) == 7


def test_default_frameworks_are_react_and_nextjs(tmp_path: Path):
    catalog = load_catalog()
    res = resolve_selection(catalog, project=tmp_path, agents=["codex"])
    assert res["frameworks"] == ["react", "nextjs"]
    assert res["platform"] == "web"
    assert "vercel-react-best-practices" in res["skills"]
    assert "next-performance" in res["skills"]
    assert "seo-audit" in res["skills"]
    assert "playwright-cli" in res["skills"]
    assert "web-perf" in res["skills"]
    assert res["seo"]["included"] is True
    assert res["i18n"]["included"] is False
    assert "i18next-localization" not in res["skills"]
    assert "ads-audit" not in res["skills"]


def test_explicit_framework_replaces_default(tmp_path: Path):
    catalog = load_catalog()
    res = resolve_selection(catalog, project=tmp_path, frameworks=["vue"])
    assert res["frameworks"] == ["vue"]
    assert res["platform"] == "web"
    assert "vue-best-practices" in res["skills"]
    assert "vercel-react-best-practices" not in res["skills"]
    assert "next-performance" not in res["skills"]
    assert "seo-audit" in res["skills"]


@pytest.mark.parametrize(
    ("frameworks", "expected_fw", "expected_platform", "expected_skill"),
    [
        (["react"], ["react"], "web", "vercel-react-best-practices"),
        (["nextjs"], ["nextjs"], "web", "next-bundle-optimizer"),
        (["vue"], ["vue"], "web", "vue-router-best-practices"),
        (["angular"], ["angular"], "web", "angular-developer"),
        (["svelte"], ["svelte"], "web", "svelte-core-bestpractices"),
        (["react-native"], ["react-native"], "native", "react-native-best-practices"),
        (["expo"], ["expo", "react-native"], "native", "expo-router"),
        (["vue", "expo"], ["vue", "expo", "react-native"], "mixed", "expo-native-ui"),
    ],
)
def test_framework_matrix(
    tmp_path: Path, frameworks, expected_fw, expected_platform, expected_skill
):
    catalog = load_catalog()
    res = resolve_selection(catalog, project=tmp_path, frameworks=frameworks)
    assert res["frameworks"] == expected_fw
    assert res["platform"] == expected_platform
    assert expected_skill in res["skills"]
    assert len(res["skills"]) == len(set(res["skills"]))
    if expected_platform == "native":
        assert "seo-audit" not in res["skills"]
        assert "playwright-cli" not in res["skills"]
        assert "web-perf" not in res["skills"]
        assert "design-taste-frontend" in res["skills"]
        assert "security-review" in res["skills"]
        assert "review-and-refactor" in res["skills"]
    else:
        assert "seo-audit" in res["skills"]
        assert "playwright-cli" in res["skills"]
        assert "web-perf" in res["skills"]


def test_expo_includes_react_native_not_reverse():
    assert normalize_frameworks(["expo"]) == ["expo", "react-native"]
    assert normalize_frameworks(["react-native"]) == ["react-native"]
    assert normalize_frameworks(["expo", "react-native", "expo"]) == ["expo", "react-native"]
    assert classify_platform(["react-native"]) == "native"
    assert classify_platform(["expo", "react-native"]) == "native"
    assert classify_platform(["react", "expo"]) == "mixed"


def test_i18next_auto_detection(tmp_path: Path):
    catalog = load_catalog()
    # Unknown/missing package.json -> skipped
    ok, reason = detect_i18next(tmp_path)
    assert not ok
    assert "skipped" in reason

    # package.json without i18next -> skipped
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {"react": "19"}}))
    assert not detect_i18next(tmp_path)[0]

    # package.json with react-i18next -> detected
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {"react-i18next": "15"}}))
    res = resolve_selection(catalog, project=tmp_path, frameworks=["react"])
    assert res["i18n"]["included"] is True
    assert "i18next-localization" in res["skills"]

    # Broken package.json -> safely skipped
    (tmp_path / "package.json").write_text("{broken json")
    ok, reason = detect_i18next(tmp_path)
    assert not ok
    assert "skipped" in reason

    # Config file detection
    (tmp_path / "package.json").unlink()
    (tmp_path / "i18next.config.ts").write_text("export default {};")
    assert detect_i18next(tmp_path)[0]


def test_optional_flags_are_independent(tmp_path: Path):
    catalog = load_catalog()
    # --analytics does NOT pull --ads
    analytics_res = resolve_selection(
        catalog, project=tmp_path, frameworks=["react"], analytics=True
    )
    assert "analytics" in analytics_res["skills"]
    assert "ads-audit" not in analytics_res["skills"]

    # --ads adds exactly one ads-audit
    ads_res = resolve_selection(catalog, project=tmp_path, frameworks=["react-native"], ads=True)
    assert ads_res["skills"].count("ads-audit") == 1
    assert "analytics" not in ads_res["skills"]

    # --ci does NOT pull any cloud; adds eas-workflows only with expo
    ci_web = resolve_selection(catalog, project=tmp_path, frameworks=["react"], ci=True)
    assert "gh-fix-ci" in ci_web["skills"]
    assert "eas-workflows" not in ci_web["skills"]
    for cloud_skill in ("deploy-to-vercel", "wrangler", "aws-amplify", "azure-deploy"):
        assert cloud_skill not in ci_web["skills"]

    ci_expo = resolve_selection(catalog, project=tmp_path, frameworks=["expo"], ci=True)
    assert "gh-fix-ci" in ci_expo["skills"]
    assert "eas-workflows" in ci_expo["skills"]

    # --monitoring and --figma add their skills and warnings
    opt_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["react"],
        monitoring=True,
        figma=True,
        clouds=["vercel", "cloudflare", "aws", "azure"],
    )
    assert "sentry" in opt_res["skills"]
    assert "figma-implement-design" in opt_res["skills"]
    assert "deploy-to-vercel" in opt_res["skills"]
    assert "wrangler" in opt_res["skills"]
    assert "aws-amplify" in opt_res["skills"]
    assert "azure-deploy" in opt_res["skills"]
    assert any("curl" in w for w in opt_res["warnings"])
    assert any("Figma Developer Terms" in w for w in opt_res["warnings"])


def test_agents_are_passed_and_deduplicated(tmp_path: Path):
    catalog = load_catalog()
    res = resolve_selection(
        catalog,
        project=tmp_path,
        agents=["codex", "antigravity", "codex"],
        frameworks=["angular"],
    )
    assert res["agents"] == ["codex", "antigravity"]
    for cmd, _ in res["commands"]:
        idx = cmd.index("--agent")
        assert cmd[idx + 1 : idx + 3] == ["codex", "antigravity"]


def test_existing_skill_is_preserved(tmp_path: Path, monkeypatch):
    target = tmp_path / ".agents/skills/example"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("existing", encoding="utf-8")
    monkeypatch.setattr("subprocess.run", lambda *a, **kw: pytest.fail("unexpected download"))
    with pytest.raises(ValueError, match="already exists"):
        install([(["npx"], ["example"])], tmp_path)
    assert (target / "SKILL.md").read_text(encoding="utf-8") == "existing"


def test_failed_download_leaves_project_untouched(tmp_path: Path, monkeypatch):
    def fail(*args, **kwargs):
        raise OSError("download failed")

    monkeypatch.setattr("subprocess.run", fail)
    with pytest.raises(OSError, match="download failed"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()


def test_partial_copy_failure_rolls_back_only_new_skills(tmp_path: Path, monkeypatch):
    existing = tmp_path / ".agents/skills/preexisting"
    existing.mkdir(parents=True)
    (existing / "SKILL.md").write_text("keep-me", encoding="utf-8")

    def download(command, *, cwd, check):
        for name in ("one", "two"):
            skill = cwd / ".agents/skills" / name
            skill.mkdir(parents=True, exist_ok=True)
            (skill / "SKILL.md").write_text(name, encoding="utf-8")

    real_copytree = shutil.copytree

    def flaky_copytree(src, dst, *args, **kwargs):
        if Path(dst).name == "two":
            raise OSError("disk full")
        return real_copytree(src, dst, *args, **kwargs)

    monkeypatch.setattr("subprocess.run", download)
    monkeypatch.setattr("shutil.copytree", flaky_copytree)
    with pytest.raises(OSError, match="disk full"):
        install([(["npx"], ["one", "two"])], tmp_path)

    assert (existing / "SKILL.md").read_text(encoding="utf-8") == "keep-me"
    assert not (tmp_path / ".agents/skills/one").exists()
    assert not (tmp_path / ".agents/skills/two").exists()


def test_symlink_destination_is_rejected(tmp_path: Path):
    other = tmp_path / "other"
    other.mkdir()
    (tmp_path / ".agents").symlink_to(other, target_is_directory=True)
    with pytest.raises(ValueError, match="symlink"):
        install([(["npx"], ["example"])], tmp_path)


def test_staged_skills_are_copied(tmp_path: Path, monkeypatch):
    def download(command, *, cwd, check):
        assert check
        skill = cwd / ".agents/skills/example"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("upstream", encoding="utf-8")

    monkeypatch.setattr("subprocess.run", download)
    install([(["npx"], ["example"])], tmp_path)
    assert (tmp_path / ".agents/skills/example/SKILL.md").read_text(encoding="utf-8") == "upstream"


def test_staged_skill_symlink_is_rejected(tmp_path: Path, monkeypatch):
    def download(command, *, cwd, check):
        base = cwd / ".agents/skills"
        base.mkdir(parents=True)
        other = cwd / "outside"
        other.mkdir()
        (other / "SKILL.md").write_text("outside", encoding="utf-8")
        (base / "example").symlink_to(other, target_is_directory=True)

    monkeypatch.setattr("subprocess.run", download)
    with pytest.raises(ValueError, match="unsafe staged skill"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()


def test_missing_staged_skill_is_rejected(tmp_path: Path, monkeypatch):
    monkeypatch.setattr("subprocess.run", lambda *args, **kwargs: None)
    with pytest.raises(ValueError, match="Missing or unsafe staged skill"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()


def test_duplicate_names_in_install_plan_are_rejected(tmp_path: Path):
    with pytest.raises(ValueError, match="Duplicate skill names"):
        install([(["npx"], ["dup"]), (["npx"], ["dup"])], tmp_path)


def test_audit_and_aso_groups_by_platform(tmp_path: Path):
    catalog = load_catalog()

    # Web project can opt into web-audit and ai-seo without pulling aso
    web_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["nextjs"],
        web_audit=True,
        ai_seo=True,
    )
    assert "web-quality-audit" in web_res["skills"]
    assert "ai-seo" in web_res["skills"]
    assert "schema" in web_res["skills"]
    assert "aso" not in web_res["skills"]
    assert any("Chrome DevTools MCP" in w for w in web_res["warnings"])

    # Pure native project can opt into aso without pulling web-only audit skills
    native_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["expo"],
        web_audit=True,
        ai_seo=True,
        aso=True,
    )
    assert native_res["platform"] == "native"
    assert "aso" in native_res["skills"]
    for web_only in (
        "web-quality-audit",
        "ai-seo",
        "schema",
        "seo-audit",
        "playwright-cli",
        "web-perf",
    ):
        assert web_only not in native_res["skills"]
    assert any("web-audit skipped" in w for w in native_res["warnings"])
    assert any("ai-seo skipped" in w for w in native_res["warnings"])
    assert any("asc --read-only" in w for w in native_res["warnings"])

    # Mixed project supports web-audit, ai-seo, and aso together
    mixed_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["vue", "expo"],
        web_audit=True,
        ai_seo=True,
        aso=True,
    )
    assert mixed_res["platform"] == "mixed"
    for skill in ("web-quality-audit", "ai-seo", "schema", "aso"):
        assert skill in mixed_res["skills"]


def test_animation_groups_by_framework_and_use_case(tmp_path: Path):
    catalog = load_catalog()

    # Default bundle does NOT include any animation skills
    default_res = resolve_selection(catalog, project=tmp_path, frameworks=["react", "nextjs"])
    for anim in (
        "motion-framer",
        "gsap-core",
        "gsap-react",
        "gsap-frameworks",
        "gsap-timeline",
        "gsap-scrolltrigger",
        "gsap-performance",
    ):
        assert anim not in default_res["skills"]

    # React + Motion + GSAP core + scrolltrigger
    react_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["react", "nextjs"],
        motion=True,
        gsap=True,
        gsap_scroll=True,
    )
    assert "motion-framer" in react_res["skills"]
    assert "gsap-core" in react_res["skills"]
    assert "gsap-react" in react_res["skills"]
    assert "gsap-scrolltrigger" in react_res["skills"]
    assert "gsap-frameworks" not in react_res["skills"]
    assert "gsap-timeline" not in react_res["skills"]
    assert "gsap-performance" not in react_res["skills"]
    assert any("reducedMotion" in w for w in react_res["warnings"])
    assert any("prefers-reduced-motion" in w for w in react_res["warnings"])

    # Vue + Motion + GSAP: React-only motion-framer and gsap-react are NOT included
    vue_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["vue"],
        motion=True,
        gsap=True,
        gsap_timeline=True,
        gsap_perf=True,
    )
    assert "motion-framer" not in vue_res["skills"]
    assert "gsap-react" not in vue_res["skills"]
    assert "gsap-core" in vue_res["skills"]
    assert "gsap-frameworks" in vue_res["skills"]
    assert "gsap-timeline" in vue_res["skills"]
    assert "gsap-performance" in vue_res["skills"]
    assert any("motion skipped" in w for w in vue_res["warnings"])

    # Pure native skips both motion and gsap
    native_res = resolve_selection(
        catalog,
        project=tmp_path,
        frameworks=["expo"],
        motion=True,
        gsap=True,
    )
    assert "motion-framer" not in native_res["skills"]
    assert "gsap-core" not in native_res["skills"]
    assert any("gsap skipped" in w for w in native_res["warnings"])
