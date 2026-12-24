"""Catalog listing, installation status check, and audit/motion router for TD Skills."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
BUNDLED_CATALOG = SCRIPT_DIR / "frontend-sources.json"
REPO_CATALOG = SCRIPT_DIR.parents[2] / "catalog" / "frontend-sources.json"
CATALOG = REPO_CATALOG if REPO_CATALOG.is_file() else BUNDLED_CATALOG

SUPPORTED_AGENTS = ("codex", "antigravity")

FIRST_PARTY_SKILLS = [
    {
        "name": "frontend",
        "group": "td-skills",
        "description": "Interactive coordinator for installing curated frontend skills.",
        "repository": "thongdn-it/skills",
        "commit": None,
        "path": "skills/frontend",
        "license": "MIT",
        "url": "https://github.com/thongdn-it/skills/tree/master/skills/frontend",
        "tags": ["td-skills", "coordinator"],
        "requires_api": False,
    },
    {
        "name": "td-skills",
        "group": "td-skills",
        "description": "Registry and audit router for TD Skills.",
        "repository": "thongdn-it/skills",
        "commit": None,
        "path": "skills/td-skills",
        "license": "MIT",
        "url": "https://github.com/thongdn-it/skills/tree/master/skills/td-skills",
        "tags": ["td-skills", "router"],
        "requires_api": False,
    },
    {
        "name": "taskrudder",
        "group": "td-skills",
        "description": "Project delivery, Jira/Confluence handoffs, and quality gates.",
        "repository": "thongdn-it/skills",
        "commit": None,
        "path": "skills/taskrudder",
        "license": "MIT",
        "url": "https://github.com/thongdn-it/skills/tree/master/skills/taskrudder",
        "tags": ["td-skills", "delivery"],
        "requires_api": True,
    },
]

SKILL_METADATA = {
    "web-quality-audit": (
        "web-audit",
        "Evidence-led Lighthouse 13+ Performance, a11y, SEO & Best Practices audit.",
        True,
    ),
    "seo-audit": ("seo", "Technical and on-page SEO audit.", False),
    "ai-seo": (
        "ai-seo",
        "AI search discoverability (ChatGPT, Perplexity, AI Overviews, llms.txt).",
        False,
    ),
    "schema": ("ai-seo", "JSON-LD Schema.org structured data validation and generation.", False),
    "aso": ("aso", "Apple App Store and Google Play ASO listing audit.", True),
    "ads-audit": ("ads", "Web and mobile advertising, tracking, and policy audit.", False),
    "web-perf": ("common-web", "Website loading and interaction performance optimization.", False),
    "security-review": ("common-all", "Frontend and code security review.", False),
    "web-design-guidelines": (
        "common-all",
        "UI accessibility, layout, and web interface guidelines.",
        False,
    ),
    "motion-framer": (
        "animation",
        "Motion (motion/react) & Framer Motion components, gestures, and layout.",
        False,
    ),
    "gsap-core": ("animation", "GSAP core tweens, easing, staggers, and matchMedia.", False),
    "gsap-react": ("animation", "GSAP useGSAP() hook and unmount cleanup for React/Next.", False),
    "gsap-frameworks": ("animation", "GSAP lifecycle and cleanup for Vue/Svelte/Angular.", False),
    "gsap-timeline": ("animation", "GSAP timelines, nesting, and choreography.", False),
    "gsap-scrolltrigger": ("animation", "GSAP ScrollTrigger pinning, scrub, and parallax.", False),
    "gsap-performance": ("animation", "GSAP 60fps transform/opacity optimization.", False),
}

AGENT_SKILL_DIRS = {
    "codex": (".agents/skills", ".codex/skills"),
    "antigravity": (".agents/skills", ".gemini/antigravity/skills"),
}


def load_catalog_entries(catalog_path: Path = CATALOG) -> list[dict]:
    """Load first-party TD Skills and curated upstream catalog entries."""
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    entries: list[dict] = [dict(item) for item in FIRST_PARTY_SKILLS]
    seen = {item["name"] for item in entries}
    for source in data.get("sources", []):
        repo = source["repository"]
        commit = source["commit"]
        src_path = source["path"]
        lic = source.get("license", "Unknown")
        pinned_url = f"https://github.com/{repo}/tree/{commit}/{src_path}"
        for name, tags in source.get("skills", {}).items():
            if name in seen:
                continue
            seen.add(name)
            meta = SKILL_METADATA.get(name)
            group = meta[0] if meta else (tags[0] if tags else "other")
            desc = meta[1] if meta else f"Upstream skill from {repo} ({', '.join(tags)})."
            req_api = meta[2] if meta else False
            entries.append(
                {
                    "name": name,
                    "group": group,
                    "description": desc,
                    "repository": repo,
                    "commit": commit,
                    "path": src_path,
                    "license": lic,
                    "url": pinned_url,
                    "tags": list(tags),
                    "requires_api": req_api,
                }
            )
    return entries


def _scan_roots(project: Path, home: Path, agents: list[str]) -> tuple[list[Path], list[str]]:
    roots: list[Path] = []
    warnings: list[str] = []
    for agent in agents:
        if agent not in SUPPORTED_AGENTS:
            warnings.append(f"Unsupported agent scope: {agent}")
            continue
        for rel in AGENT_SKILL_DIRS[agent]:
            for base in (project, home):
                candidate = base / rel
                if candidate not in roots:
                    roots.append(candidate)
    return roots, warnings


def _load_manifest(home: Path) -> tuple[dict, str | None]:
    manifest_path = home / ".agents" / "frontend-skills-sources.json"
    if manifest_path.is_symlink():
        return {}, "Global source manifest is a symlink; provenance unverified."
    if not manifest_path.exists():
        return {}, None
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return data, None
        return {}, "Global source manifest has invalid format."
    except (OSError, json.JSONDecodeError) as exc:
        return {}, f"Could not read global source manifest: {exc}"


def inspect_install_status(
    entries: list[dict],
    *,
    project: Path,
    home: Path | None = None,
    agents: list[str] | None = None,
) -> dict:
    """Check installation status across project-local and global agent skill paths."""
    resolved_home = (home or Path.home()).resolve()
    resolved_project = project.resolve()
    selected_agents = list(dict.fromkeys(agents or list(SUPPORTED_AGENTS)))
    roots, warnings = _scan_roots(resolved_project, resolved_home, selected_agents)
    manifest, manifest_warning = _load_manifest(resolved_home)
    if manifest_warning:
        warnings.append(manifest_warning)

    has_unsupported = any(a not in SUPPORTED_AGENTS for a in selected_agents)
    results: list[dict] = []

    for entry in entries:
        name = entry["name"]
        found_paths: list[str] = []
        broken_or_unverified = False
        mismatch = False

        for root in roots:
            if not root.exists():
                continue
            if not root.is_dir():
                broken_or_unverified = True
                continue
            skill_dir = root / name
            if skill_dir.is_symlink() and not skill_dir.exists():
                broken_or_unverified = True
                continue
            if skill_dir.exists():
                if (skill_dir / "SKILL.md").is_file():
                    scope = "project" if resolved_project in skill_dir.parents else "global"
                    found_paths.append(f"{scope}:{skill_dir}")
                else:
                    mismatch = True

        recorded = manifest.get(name)
        if found_paths and isinstance(recorded, dict) and entry.get("commit"):
            expected_url = entry["url"]
            if recorded.get("source") and recorded.get("source") != expected_url:
                mismatch = True

        if mismatch:
            status = "source/version mismatch"
        elif found_paths:
            status = "installed"
        elif broken_or_unverified or has_unsupported or not roots:
            status = "unknown/unverified"
        else:
            status = "not installed"

        results.append(
            {
                **entry,
                "status": status,
                "locations": found_paths,
            }
        )

    return {
        "project": str(resolved_project),
        "agents": selected_agents,
        "scanned_roots": [str(r) for r in roots],
        "warnings": warnings,
        "skills": results,
    }


def detect_project_context(project: Path) -> dict:
    """Detect web/native/animation hints from project files without mutating anything."""
    frameworks: list[str] = []
    pkg_path = project / "package.json"
    if pkg_path.is_file() and not pkg_path.is_symlink():
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pkg = {}
        deps = set()
        if isinstance(pkg, dict):
            for sec in ("dependencies", "devDependencies", "peerDependencies"):
                val = pkg.get(sec)
                if isinstance(val, dict):
                    deps.update(str(k) for k in val)
        if "next" in deps:
            frameworks.append("nextjs")
        if "react" in deps:
            frameworks.append("react")
        if "vue" in deps:
            frameworks.append("vue")
        if "@angular/core" in deps:
            frameworks.append("angular")
        if "svelte" in deps:
            frameworks.append("svelte")
        if "expo" in deps:
            frameworks.append("expo")
        if "react-native" in deps:
            frameworks.append("react-native")

    has_ios = (project / "ios").is_dir()
    has_android = (project / "android").is_dir()
    has_native = has_ios or has_android or any(
        fw in ("expo", "react-native") for fw in frameworks
    )
    has_web = any(fw in ("react", "nextjs", "vue", "angular", "svelte") for fw in frameworks)
    if has_web and has_native:
        platform = "mixed"
    elif has_native:
        platform = "native"
    elif has_web or (project / "index.html").is_file():
        platform = "web"
    else:
        platform = "unknown"

    return {
        "frameworks": frameworks,
        "platform": platform,
        "has_ios": has_ios,
        "has_android": has_android,
    }


def route_request(
    query: str,
    *,
    project: Path,
    platform_override: str | None = None,
) -> dict:
    """Route an audit or animation request to matching TD Skills or ask for clarification."""
    q = query.lower().strip()
    ctx = detect_project_context(project)
    frameworks = ctx["frameworks"]
    platform = platform_override or ctx["platform"]

    is_aso = any(k in q for k in ("aso", "app store", "play store", "audit app", "ch play"))
    is_anim = any(
        k in q for k in ("motion", "gsap", "animation", "animate", "scrolltrigger", "parallax")
    )
    is_seo_ai = any(
        k in q for k in ("seo", "ai search", "ai-seo", "aeo", "geo", "schema", "llms.txt")
    )
    is_sec = any(k in q for k in ("security", "bảo mật", "xss", "csrf", "vuln"))
    is_ads = any(k in q for k in ("ads", "quảng cáo", "adwords", "meta ads", "google ads"))
    is_a11y = any(k in q for k in ("accessibility", "a11y", "wcag", "screen reader"))
    is_web_perf = any(
        k in q for k in ("lighthouse", "core web vitals", "lcp", "inp", "cls", "web quality")
    )
    is_ambiguous_perf = (
        any(k in q for k in ("performance", "audit", "check", "hiệu năng", "kiểm tra"))
        and not any((is_aso, is_anim, is_seo_ai, is_sec, is_ads, is_a11y, is_web_perf))
    )

    if is_aso or (platform == "native" and "app" in q):
        stores: list[str] = []
        if "ios" in q or "app store" in q or ctx["has_ios"]:
            stores.append("ios")
        if "android" in q or "play store" in q or ctx["has_android"]:
            stores.append("android")
        if not stores:
            return {
                "intent": "mobile-aso",
                "needs_clarification": True,
                "question": (
                    "Target store platform missing: choose iOS App Store, "
                    "Google Play (Android), or Both. Note: ASO listing audit (aso) "
                    "is separate from app runtime/UI performance."
                ),
                "choices": ["iOS", "Android", "Both"],
                "recommended_skills": ["aso"],
                "runtime_skills": ["react-native-best-practices", "expo-native-ui"],
                "prerequisites": [
                    "Optional: App Store Connect CLI (`asc --read-only`) or store export/URL."
                ],
                "context": ctx,
            }
        return {
            "intent": "mobile-aso",
            "needs_clarification": False,
            "stores": stores,
            "recommended_skills": ["aso"],
            "runtime_skills": ["react-native-best-practices", "expo-native-ui"],
            "prerequisites": [
                "Offline listing/metadata audit works without credentials; live App Store "
                "Connect metrics require user-configured `asc --read-only`."
            ],
            "context": ctx,
        }

    if is_ambiguous_perf:
        return {
            "intent": "audit-ambiguous",
            "needs_clarification": True,
            "question": (
                "Specify the audit scope: Web Performance/Lighthouse, "
                "SEO + AI Discoverability, Security, Accessibility, Ads, ASO, or Combined."
            ),
            "choices": [
                {"scope": "web-performance", "skills": ["web-quality-audit", "web-perf"]},
                {"scope": "seo-ai", "skills": ["seo-audit", "ai-seo", "schema"]},
                {"scope": "security", "skills": ["security-review"]},
                {
                    "scope": "accessibility",
                    "skills": ["web-quality-audit", "web-design-guidelines"],
                },
                {"scope": "ads", "skills": ["ads-audit"]},
                {"scope": "aso", "skills": ["aso"]},
                {
                    "scope": "combined",
                    "skills": ["web-quality-audit", "seo-audit", "security-review"],
                },
            ],
            "recommended_skills": [],
            "prerequisites": [
                "Live browser/Lighthouse metrics require Chrome DevTools MCP or Lighthouse CLI; "
                "source-level checks run offline."
            ],
            "context": ctx,
        }

    skills: list[str] = []
    prereqs: list[str] = []
    if is_web_perf:
        skills.extend(["web-quality-audit", "web-perf"])
        if "nextjs" in frameworks:
            skills.append("next-performance")
        prereqs.append(
            "Offline source inspection supported; live traces/Lighthouse require "
            "Chrome DevTools MCP or Lighthouse CLI."
        )
    if is_seo_ai:
        skills.extend(["seo-audit", "ai-seo", "schema"])
        prereqs.append(
            "Offline HTML/JSON-LD review supported; live URL/SERP checks need web access."
        )
    if is_sec:
        skills.append("security-review")
    if is_a11y:
        skills.extend(["web-quality-audit", "web-design-guidelines"])
    if is_ads:
        skills.append("ads-audit")
    if is_anim:
        has_react = any(fw in ("react", "nextjs") for fw in frameworks)
        if "gsap" in q or "scrolltrigger" in q or not has_react:
            skills.append("gsap-core")
            skills.append("gsap-react" if has_react else "gsap-frameworks")
            if "scroll" in q or "parallax" in q:
                skills.append("gsap-scrolltrigger")
            if "timeline" in q or "sequence" in q:
                skills.append("gsap-timeline")
            if "perf" in q or "60fps" in q:
                skills.append("gsap-performance")
        if has_react and ("motion" in q or "framer" in q or "gsap" not in q):
            skills.append("motion-framer")
        prereqs.append(
            "Animation requirement: honor prefers-reduced-motion, prefer transform/opacity, "
            "and clean up animations on component unmount."
        )

    return {
        "intent": "routed",
        "needs_clarification": False,
        "recommended_skills": list(dict.fromkeys(skills)),
        "prerequisites": prereqs,
        "context": ctx,
    }


def _format_list_markdown(report: dict) -> str:
    lines = [
        f"Project: `{report['project']}`",
        f"Agents: {', '.join(report['agents'])}",
        "",
        "| Group | Skill | Status | Source |",
        "| --- | --- | --- | --- |",
    ]
    for s in report["skills"]:
        lines.append(
            f"| `{s['group']}` | `{s['name']}` | `{s['status']}` | "
            f"[{s['repository']}]({s['url']}) |"
        )
    if report["warnings"]:
        lines.append("")
        lines.extend(f"- Warning: {w}" for w in report["warnings"])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    list_p = sub.add_parser("list", help="List TD Skills catalog and verified install status")
    list_p.add_argument("--project", type=Path, default=Path.cwd())
    list_p.add_argument("--home", type=Path, default=None)
    list_p.add_argument("--agent", action="append", default=None)
    list_p.add_argument("--group", default=None)
    list_p.add_argument("--json", action="store_true")

    route_p = sub.add_parser("route", help="Route an audit or animation request")
    route_p.add_argument("--project", type=Path, default=Path.cwd())
    route_p.add_argument("--query", required=True)
    route_p.add_argument("--platform", choices=("web", "native", "mixed"), default=None)
    route_p.add_argument("--json", action="store_true")

    args = parser.parse_args()
    if args.command == "list":
        entries = load_catalog_entries()
        if args.group:
            entries = [e for e in entries if e["group"] == args.group]
        report = inspect_install_status(
            entries, project=args.project, home=args.home, agents=args.agent
        )
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(_format_list_markdown(report))
        return 0

    if args.command == "route":
        decision = route_request(
            args.query, project=args.project, platform_override=args.platform
        )
        if args.json:
            print(json.dumps(decision, indent=2))
        else:
            print(json.dumps(decision, indent=2, ensure_ascii=False))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
