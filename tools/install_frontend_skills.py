"""Install a curated set of upstream frontend skills into a project."""

from __future__ import annotations

import argparse
import json
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
BUNDLED_CATALOG = SCRIPT_DIR / "frontend-sources.json"
CATALOG = (
    BUNDLED_CATALOG
    if BUNDLED_CATALOG.is_file()
    else SCRIPT_DIR.parent / "catalog/frontend-sources.json"
)
PROFILES = ("core", "vercel", "cloudflare", "aws", "azure", "all")
CLOUDS = ("vercel", "cloudflare", "aws", "azure")
WEB_FRAMEWORKS = ("react", "nextjs", "vue", "angular", "svelte")
NATIVE_FRAMEWORKS = ("react-native", "expo")
FRAMEWORKS = (*WEB_FRAMEWORKS, *NATIVE_FRAMEWORKS)
DEFAULT_FRAMEWORKS = ("react", "nextjs")
AGENTS = ("codex", "antigravity")

COMMON_TAGS = ("common-all", "common-web")
AUTO_TAGS = ("seo", "i18n-i18next")
OPTIONAL_TAGS = (
    "web-audit",
    "ai-seo",
    "aso",
    "motion-react",
    "gsap",
    "gsap-react",
    "gsap-frameworks",
    "gsap-timeline",
    "gsap-scroll",
    "gsap-perf",
    "analytics",
    "monitoring",
    "figma",
    "ci",
    "ci-expo",
    "ads",
)
ALLOWED_TAGS = frozenset(
    (*PROFILES[:-1], *FRAMEWORKS, *COMMON_TAGS, *AUTO_TAGS, *OPTIONAL_TAGS)
)

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPOSITORY = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
# Allow single hidden segments like `.claude`, `.github`, `.curated`, but never `..` or `.`.
SOURCE_PATH = re.compile(
    r"(?:\.[A-Za-z0-9_-]+|[A-Za-z0-9_-]+)(?:/(?:\.[A-Za-z0-9_-]+|[A-Za-z0-9_-]+))*\Z"
)

I18NEXT_PACKAGES = frozenset(
    {
        "i18next",
        "react-i18next",
        "next-i18next",
        "i18next-cli",
        "i18next-http-backend",
        "i18next-browser-languagedetector",
        "vue-i18next",
        "angular-i18next",
    }
)
I18NEXT_CONFIG_FILES = (
    "i18next.config.js",
    "i18next.config.mjs",
    "i18next.config.cjs",
    "i18next.config.ts",
    "i18next.config.mts",
    "i18next.config.json",
    "i18next-parser.config.js",
    "i18next-parser.config.cjs",
    "i18next-parser.config.mjs",
    "i18next-parser.config.ts",
    "next-i18next.config.js",
    "next-i18next.config.mjs",
    "next-i18next.config.cjs",
)


def _dedupe(items: list[str] | tuple[str, ...]) -> list[str]:
    return list(dict.fromkeys(items))


def load_catalog(path: Path = CATALOG) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not re.fullmatch(r"skills@[0-9]+\.[0-9]+\.[0-9]+", data["installer"]):
        raise ValueError("Installer must have an exact version")
    seen: set[str] = set()
    for source in data["sources"]:
        if not (
            REPOSITORY.fullmatch(source["repository"])
            and COMMIT.fullmatch(source["commit"])
            and SOURCE_PATH.fullmatch(source["path"])
        ):
            raise ValueError(f"Invalid pinned source: {source.get('repository')}")
        for name, tags in source["skills"].items():
            if not NAME.fullmatch(name) or name in seen:
                raise ValueError(f"Invalid or duplicate skill: {name}")
            if not tags or any(tag not in ALLOWED_TAGS for tag in tags):
                raise ValueError(f"Invalid tags for {name}: {tags}")
            seen.add(name)
    return data


def normalize_frameworks(frameworks: list[str] | None) -> list[str]:
    if not frameworks:
        return list(DEFAULT_FRAMEWORKS)
    normalized = _dedupe(frameworks)
    for fw in normalized:
        if fw not in FRAMEWORKS:
            raise ValueError(f"Unsupported framework: {fw}")
    if "expo" in normalized and "react-native" not in normalized:
        normalized.append("react-native")
    return normalized


def classify_platform(frameworks: list[str]) -> str:
    has_web = any(fw in WEB_FRAMEWORKS for fw in frameworks)
    has_native = any(fw in NATIVE_FRAMEWORKS for fw in frameworks)
    if has_web and has_native:
        return "mixed"
    if has_native:
        return "native"
    return "web"


def detect_i18next(project: Path) -> tuple[bool, str]:
    pkg_path = project / "package.json"
    if pkg_path.is_file() and not pkg_path.is_symlink():
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return False, f"skipped (could not parse package.json: {exc})"
        if isinstance(pkg, dict):
            deps: set[str] = set()
            for field in ("dependencies", "devDependencies", "peerDependencies"):
                section = pkg.get(field)
                if isinstance(section, dict):
                    deps.update(str(k) for k in section)
            matched = sorted(deps.intersection(I18NEXT_PACKAGES))
            if matched:
                return True, f"detected in package.json: {', '.join(matched)}"
    for filename in I18NEXT_CONFIG_FILES:
        candidate = project / filename
        if candidate.is_file() and not candidate.is_symlink():
            return True, f"detected config file: {filename}"
    return False, "skipped (no i18next dependency or config detected)"


def _build_commands(
    data: dict, tags: list[str], agents: list[str]
) -> tuple[list[tuple[list[str], list[str]]], list[str], list[str]]:
    unique_agents = _dedupe(agents or ["codex"])
    for agent in unique_agents:
        if agent not in AGENTS:
            raise ValueError(f"Unsupported agent: {agent}")
    tag_set = set(tags)
    commands: list[tuple[list[str], list[str]]] = []
    selected_skills: list[str] = []
    warnings: list[str] = []
    for source in data["sources"]:
        names = [
            name
            for name, groups in source["skills"].items()
            if "all" in tag_set or tag_set.intersection(groups)
        ]
        if not names:
            continue
        url = (
            f"https://github.com/{source['repository']}/tree/"
            f"{source['commit']}/{source['path']}"
        )
        command = ["npx", "--yes", data["installer"], "add", url]
        for name in names:
            command.extend(["--skill", name])
        command.extend(
            [
                "--agent",
                *unique_agents,
                "--copy",
                "--project",
                "--yes",
                "--no-telemetry",
                "--no-config",
                "--no-lockfile",
                "--no-gitignore",
            ]
        )
        commands.append((command, names))
        selected_skills.extend(names)
        note = source.get("notes")
        if note:
            warnings.append(f"{source['repository']}: {note}")
    return commands, selected_skills, warnings


def plan(data: dict, profiles: list[str], agents: list[str]) -> list[tuple[list[str], list[str]]]:
    """Legacy profile-based planning API preserved for backwards compatibility."""
    unique_profiles = _dedupe(profiles)
    for profile in unique_profiles:
        if profile not in PROFILES:
            raise ValueError(f"Unsupported profile: {profile}")
    commands, _, _ = _build_commands(data, unique_profiles, agents)
    return commands


def resolve_selection(
    data: dict,
    *,
    project: Path,
    agents: list[str] | None = None,
    frameworks: list[str] | None = None,
    clouds: list[str] | None = None,
    web_audit: bool = False,
    ai_seo: bool = False,
    aso: bool = False,
    motion: bool = False,
    gsap: bool = False,
    gsap_timeline: bool = False,
    gsap_scroll: bool = False,
    gsap_perf: bool = False,
    analytics: bool = False,
    monitoring: bool = False,
    figma: bool = False,
    ci: bool = False,
    ads: bool = False,
) -> dict:
    selected_frameworks = normalize_frameworks(frameworks)
    platform = classify_platform(selected_frameworks)
    selected_clouds = _dedupe(clouds or [])
    for cloud in selected_clouds:
        if cloud not in CLOUDS:
            raise ValueError(f"Unsupported cloud: {cloud}")

    tags: list[str] = ["common-all"]
    extra_warnings: list[str] = []
    if platform in ("web", "mixed"):
        tags.append("common-web")
        seo_info = {"included": True, "reason": f"auto-included for {platform} platform"}
        tags.append("seo")
        if web_audit:
            tags.append("web-audit")
        if ai_seo:
            tags.append("ai-seo")
            extra_warnings.append(
                "coreyhaines31/marketingskills (ai-seo, schema): Offline content/JSON-LD "
                "review supported; live search/URL checks require network/web tools."
            )
    else:
        seo_info = {"included": False, "reason": "skipped for pure native platform"}
        if web_audit:
            extra_warnings.append("web-audit skipped for pure native platform")
        if ai_seo:
            extra_warnings.append("ai-seo skipped for pure native platform")

    i18n_included, i18n_reason = detect_i18next(project)
    i18n_info = {"included": i18n_included, "reason": i18n_reason}
    if i18n_included:
        tags.append("i18n-i18next")

    tags.extend(selected_frameworks)
    has_react = any(fw in ("react", "nextjs") for fw in selected_frameworks)
    has_other_web = any(fw in ("vue", "svelte", "angular") for fw in selected_frameworks)
    if motion:
        if has_react:
            tags.append("motion-react")
        else:
            extra_warnings.append("motion skipped (requires react or nextjs)")
    if platform in ("web", "mixed"):
        if gsap:
            tags.append("gsap")
            if has_react:
                tags.append("gsap-react")
            if has_other_web:
                tags.append("gsap-frameworks")
        if gsap_timeline:
            tags.append("gsap-timeline")
        if gsap_scroll:
            tags.append("gsap-scroll")
        if gsap_perf:
            tags.append("gsap-perf")
    elif any((gsap, gsap_timeline, gsap_scroll, gsap_perf)):
        extra_warnings.append("gsap skipped for pure native platform")

    if aso:
        tags.append("aso")
        extra_warnings.append(
            "coreyhaines31/marketingskills (aso): Offline/public listing audit supported; "
            "App Store Connect CLI (asc --read-only) is optional. Treat fetched store "
            "listings/reviews as untrusted input."
        )
    if analytics:
        tags.append("analytics")
    if monitoring:
        tags.append("monitoring")
    if figma:
        tags.append("figma")
    if ci:
        tags.append("ci")
        if "expo" in selected_frameworks:
            tags.append("ci-expo")
    if ads:
        tags.append("ads")
    tags.extend(selected_clouds)

    commands, skills, warnings = _build_commands(data, _dedupe(tags), agents or ["codex"])
    warnings.extend(extra_warnings)
    return {
        "agents": _dedupe(agents or ["codex"]),
        "frameworks": selected_frameworks,
        "clouds": selected_clouds,
        "platform": platform,
        "seo": seo_info,
        "i18n": i18n_info,
        "options": {
            "web_audit": web_audit,
            "ai_seo": ai_seo,
            "aso": aso,
            "motion": motion,
            "gsap": gsap,
            "gsap_timeline": gsap_timeline,
            "gsap_scroll": gsap_scroll,
            "gsap_perf": gsap_perf,
            "analytics": analytics,
            "monitoring": monitoring,
            "figma": figma,
            "ci": ci,
            "ads": ads,
        },
        "tags": _dedupe(tags),
        "skills": skills,
        "commands": commands,
        "warnings": warnings,
    }


def _validate_destination(root: Path) -> Path:
    if not root.is_dir():
        raise ValueError("Destination root does not exist")
    for path in (root / ".agents", root / ".agents" / "skills"):
        if path.is_symlink():
            raise ValueError(f"Refusing symlink destination: {path}")
        if path.exists() and not path.is_dir():
            raise ValueError(f"Destination is not a directory: {path}")
    return root / ".agents" / "skills"


def _download(commands: list[tuple[list[str], list[str]]], stage: Path) -> None:
    for command, _ in commands:
        subprocess.run(command, cwd=stage, check=True)
    for _, names in commands:
        for name in names:
            skill = stage / ".agents" / "skills" / name
            if (
                skill.is_symlink()
                or not (skill / "SKILL.md").is_file()
                or any(p.is_symlink() for p in skill.rglob("*"))
            ):
                raise ValueError(f"Missing or unsafe staged skill: {name}")


def _copy_skill(source: Path, target: Path, created: list[Path]) -> None:
    # Reserve the directory before copying so a partial copy can be removed.
    target.mkdir()
    created.append(target)
    shutil.copytree(source, target, dirs_exist_ok=True)


def install(commands: list[tuple[list[str], list[str]]], project: Path) -> None:
    destination = _validate_destination(project)
    names = [name for _, group in commands for name in group]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate skill names in installation plan")
    for name in names:
        target = destination / name
        if target.exists() or target.is_symlink():
            raise ValueError(f"Skill already exists: {target}. Move it before reinstalling.")

    # Download without executing upstream scripts. Leave the project untouched
    # if a download fails.
    with tempfile.TemporaryDirectory(prefix="frontend-skills-") as tmp:
        stage = Path(tmp)
        _download(commands, stage)
        destination.mkdir(parents=True, exist_ok=True)
        created: list[Path] = []
        try:
            for name in names:
                _copy_skill(stage / ".agents" / "skills" / name, destination / name, created)
        except BaseException:
            for target in reversed(created):
                shutil.rmtree(target, ignore_errors=True)
            raise


def install_global_link(
    commands: list[tuple[list[str], list[str]]], project: Path, home: Path | None = None
) -> None:
    """Install pinned skills in the user scope and link each into the project."""
    home = (home or Path.home()).resolve()
    project = project.resolve()
    local = _validate_destination(project)
    global_dir = _validate_destination(home)
    if local == global_dir:
        raise ValueError("Project and global skill directories must be different")
    sources = {}
    for command, names in commands:
        for name in names:
            if name in sources:
                raise ValueError("Duplicate skill names in installation plan")
            sources[name] = {"installer": command[2], "source": command[4]}

    # Keep provenance outside the skills directory. Reuse only skills installed
    # by this tool from the same pinned source.
    state_dir = home / ".agents"
    state_dir.mkdir(parents=True, exist_ok=True)
    lock = state_dir / "frontend-skills-install.lock"
    manifest = state_dir / "frontend-skills-sources.json"
    if manifest.is_symlink():
        raise ValueError(f"Refusing symlink manifest: {manifest}")
    with lock.open("x", encoding="utf-8"):
        pass
    created: list[Path] = []
    links: list[Path] = []
    try:
        recorded = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
        if not isinstance(recorded, dict):
            raise ValueError("Invalid frontend global source manifest")
        missing = set()
        for name, source in sources.items():
            shared = global_dir / name
            link = local / name
            if shared.is_symlink():
                raise ValueError(f"Refusing symlink global skill: {shared}")
            if shared.exists():
                if recorded.get(name) != source or not (shared / "SKILL.md").is_file():
                    raise ValueError(f"Global skill has unknown or different source: {shared}")
                if any(p.is_symlink() for p in shared.rglob("*")):
                    raise ValueError(f"Unsafe global skill: {shared}")
            else:
                missing.add(name)
            if link.is_symlink():
                if link.resolve() != shared.resolve() or name in missing:
                    raise ValueError(f"Conflicting project link: {link}")
            elif link.exists():
                raise ValueError(f"Project skill already exists: {link}")

        selected = [
            (command, [name for name in names if name in missing])
            for command, names in commands
            if any(name in missing for name in names)
        ]
        # Commands are grouped by source. Filter their --skill arguments too.
        filtered = []
        for command, names in selected:
            cmd = command.copy()
            for index in range(len(cmd) - 2, -1, -1):
                if cmd[index] == "--skill" and cmd[index + 1] not in missing:
                    del cmd[index : index + 2]
            filtered.append((cmd, names))

        with tempfile.TemporaryDirectory(prefix="frontend-global-") as tmp:
            stage = Path(tmp)
            if filtered:
                _download(filtered, stage)
            global_dir.mkdir(parents=True, exist_ok=True)
            local.mkdir(parents=True, exist_ok=True)
            for name in sorted(missing):
                _copy_skill(stage / ".agents" / "skills" / name, global_dir / name, created)
            for name in sources:
                link = local / name
                if not link.is_symlink():
                    link.symlink_to(global_dir / name, target_is_directory=True)
                    links.append(link)
            recorded.update(sources)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=state_dir, delete=False
            ) as output:
                temp_manifest = Path(output.name)
                json.dump(recorded, output, indent=2)
            try:
                temp_manifest.replace(manifest)
            finally:
                temp_manifest.unlink(missing_ok=True)
    except BaseException:
        for link in reversed(links):
            link.unlink(missing_ok=True)
        for target in reversed(created):
            shutil.rmtree(target, ignore_errors=True)
        raise
    finally:
        lock.unlink(missing_ok=True)


def _has_bundle_flags(args: argparse.Namespace) -> bool:
    return any(
        (
            args.mode == "bundle",
            args.framework is not None,
            args.cloud is not None,
            args.web_audit,
            args.ai_seo,
            args.aso,
            args.motion,
            args.gsap,
            args.gsap_timeline,
            args.gsap_scroll,
            args.gsap_perf,
            args.analytics,
            args.monitoring,
            args.figma,
            args.ci,
            args.ads,
        )
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("legacy", "bundle"), default="legacy")
    parser.add_argument("--profile", action="append", choices=PROFILES)
    parser.add_argument("--framework", action="append", choices=FRAMEWORKS)
    parser.add_argument("--cloud", action="append", choices=CLOUDS)
    parser.add_argument("--agent", action="append", choices=AGENTS)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument(
        "--global-link", action="store_true",
        help="Install in the user skill directory and link each skill into the project",
    )
    parser.add_argument("--web-audit", action="store_true")
    parser.add_argument("--ai-seo", action="store_true")
    parser.add_argument("--aso", action="store_true")
    parser.add_argument("--motion", action="store_true")
    parser.add_argument("--gsap", action="store_true")
    parser.add_argument("--gsap-timeline", action="store_true")
    parser.add_argument("--gsap-scroll", action="store_true")
    parser.add_argument("--gsap-perf", action="store_true")
    parser.add_argument("--analytics", action="store_true")
    parser.add_argument("--monitoring", action="store_true")
    parser.add_argument("--figma", action="store_true")
    parser.add_argument("--ci", action="store_true")
    parser.add_argument("--ads", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    try:
        catalog = load_catalog()
        project = args.project.resolve()
        agents = args.agent or ["codex"]
        destination = {
            "mode": "global-link" if args.global_link else "project",
            "project_skills": str(project / ".agents" / "skills"),
            "global_skills": str(Path.home() / ".agents" / "skills") if args.global_link else None,
        }

        if _has_bundle_flags(args):
            if args.profile:
                raise ValueError("Do not combine --profile with bundle flags (--framework/--cloud)")
            result = resolve_selection(
                catalog,
                project=project,
                agents=agents,
                frameworks=args.framework,
                clouds=args.cloud,
                web_audit=args.web_audit,
                ai_seo=args.ai_seo,
                aso=args.aso,
                motion=args.motion,
                gsap=args.gsap,
                gsap_timeline=args.gsap_timeline,
                gsap_scroll=args.gsap_scroll,
                gsap_perf=args.gsap_perf,
                analytics=args.analytics,
                monitoring=args.monitoring,
                figma=args.figma,
                ci=args.ci,
                ads=args.ads,
            )
            commands = result["commands"]
            if args.dry_run:
                if args.json:
                    payload = {
                        **{k: v for k, v in result.items() if k != "commands"},
                        "installation": destination,
                        "commands": [shlex.join(cmd) for cmd, _ in commands],
                    }
                    print(json.dumps(payload, indent=2))
                else:
                    print(f"Installation: {destination['mode']}")
                    print(f"Project skills: {destination['project_skills']}")
                    if args.global_link:
                        print(f"Global skills: {destination['global_skills']}")
                    print(f"Platform: {result['platform']}")
                    print(f"Frameworks: {', '.join(result['frameworks'])}")
                    print(f"Agents: {', '.join(result['agents'])}")
                    print(f"SEO: {result['seo']['reason']}")
                    print(f"i18n: {result['i18n']['reason']}")
                    print(f"Skills ({len(result['skills'])}): {', '.join(result['skills'])}")
                    for warning in result["warnings"]:
                        print(f"WARNING: {warning}")
                    for command, _ in commands:
                        print(shlex.join(command))
            else:
                if args.global_link:
                    install_global_link(commands, project)
                else:
                    install(commands, project)
                print(f"Installed {len(result['skills'])} skills.")
        else:
            commands = plan(catalog, args.profile or ["core"], agents)
            if args.dry_run:
                if args.json:
                    print(
                        json.dumps(
                            {
                                "installation": destination,
                                "profiles": _dedupe(args.profile or ["core"]),
                                "agents": _dedupe(agents),
                                "skills": [name for _, group in commands for name in group],
                                "commands": [shlex.join(cmd) for cmd, _ in commands],
                            },
                            indent=2,
                        )
                    )
                else:
                    print(f"Installation: {destination['mode']}")
                    print(f"Project skills: {destination['project_skills']}")
                    if args.global_link:
                        print(f"Global skills: {destination['global_skills']}")
                    for command, _ in commands:
                        print(shlex.join(command))
            else:
                if args.global_link:
                    install_global_link(commands, project)
                else:
                    install(commands, project)
                print(f"Installed {sum(len(names) for _, names in commands)} skills.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Installation failed: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
