"""Find selected static ad-related source hints without executing project code."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from source_reader import SourceSkipped, read_source

SKIP_DIRS = {
    ".git",
    ".venv",
    ".gradle",
    ".dart_tool",
    "node_modules",
    "vendor",
    "build",
    "dist",
    "Pods",
}
EXTENSIONS = {
    ".json",
    ".yaml",
    ".yml",
    ".gradle",
    ".kts",
    ".dart",
    ".swift",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".kt",
    ".java",
    ".xml",
    ".html",
    ".plist",
    ".m", ".mm", ".h", ".cjs", ".mjs", ".vue", ".cs", ".php",
}
MAX_FILE_BYTES = 1_000_000
PATTERNS = {
    "mediation_dependency": re.compile(r"\bcom\.google\.ads\.mediation:[a-z0-9_.-]+", re.I),
    "sdk_dependency": re.compile(
        r"(?:\bgoogle_mobile_ads\b|\breact-native-google-mobile-ads\b|com\.google\.android\.gms:play-services-ads)",
        re.I,
    ),
    "sdk_import": re.compile(
        r"^\s*(?:import\s+GoogleMobileAds\b|import\s+['\"]package:google_mobile_ads/)", re.I
    ),
    "network_sdk": re.compile(
        r"\b(?:adsbygoogle|googletag|googleads|admob|adsterra|applovin|"
        r"maxsdk|unityads|unity-ads|facebook-ads|fbaudience|"
        r"ironsource|levelplay|pangle|inmobi)\b", re.I
    ),
    "mediation_adapter": re.compile(
        r"\b(?:com\.google\.ads\.mediation|mediation[-_.]adapter|"
        r"applovin[-_.]sdk|unity[-_.]ads|ironsource[-_.]sdk)\b", re.I
    ),
    "placement_hint": re.compile(
        r"(?:\badsbygoogle\b|\b(?:GADBannerView|BannerAd|InterstitialAd|RewardedAd)\b|\badUnitId\b)",
        re.I,
    ),
    "consent_hint": re.compile(
        r"(?:\brequestTrackingAuthorization\s*(?:\(|\{)|\brequestConsentInfoUpdate\s*\(|"
        r"\bConsentInformation\b|\bUserMessagingPlatform\b|\bAppTrackingTransparency\b|"
        r"\bATTrackingManager\b|\bIABTCF_\w+|\b__tcfapi\b|\bgooglefc\b|"
        r"\bgatherConsent\s*\()", re.I
    ),
    "consent_state_hint": re.compile(
        r"\b(?:canRequestAds|canRenderAds|requestNonPersonalizedAdsOnly|"
        r"requestNonPersonalizedAds)\b"
    ),
    "ad_initialization_hint": re.compile(
        r"\b(?:initializeAds\s*\(|mobileAds\s*\(\s*\)\s*\.\s*initialize\s*\()"
    ),
    "ad_script_hint": re.compile(
        r"(?:googlesyndication\.com/pagead/|"
        r"securepubads\.g\.doubleclick\.net/tag/|"
        r"\b\w+\.src\s*=\s*[\x27\x22\x60]https?://ads\.[a-z0-9.-]+/)", re.I
    ),
    "ad_report_hint": re.compile(
        r"(?:\b(?:submitAdViolationReport|submitAdReport|reportAd)\s*\(|"
        r"/api/ads/report\b)", re.I
    ),
    "dynamic_flag": re.compile(
        r"\b(?:ads_enabled|ad_enabled|enable_ads|show_ads|adsEnabled|"
        r"enableAds|showAds|isAdsEnabled)\b", re.I
    ),
    "remote_config_hint": re.compile(r"\b(?:remoteConfig|FirebaseRemoteConfig)\b"),
    "tier_gate": re.compile(r"\btier\b.*\b(?:free|pro)\b|\b(?:free|pro)\b.*\btier\b", re.I),
}


def without_js_line_comment(line: str) -> str:
    """Remove a trailing JS line comment while preserving quoted URLs."""
    quote = None
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
        elif quote and char == "\\":
            escaped = True
        elif quote:
            if char == quote:
                quote = None
        elif char in ("'", '"', "`"):
            quote = char
        elif line[index:index + 2] == "//":
            return line[:index]
    return line


def scan(root: Path) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("project root must be a directory")
    signals = []
    warnings = []

    def walk_error(_error: OSError) -> None:
        warnings.append("Could not inspect one or more project directories")

    for parent, dirs, files in os.walk(root, followlinks=False, onerror=walk_error):
        directory = Path(parent)
        dirs[:] = sorted(
            d
            for d in dirs
            if d not in SKIP_DIRS and not d.startswith(".") and not (directory / d).is_symlink()
        )
        for filename in sorted(files):
            path = directory / filename
            if path.suffix.lower() not in EXTENSIONS and filename != "Podfile":
                continue
            relative = path.relative_to(root).as_posix()
            try:
                if path.is_symlink() or not path.resolve().is_relative_to(root):
                    warnings.append(f"Skipped symlink or out-of-root file: {relative}")
                    continue
                content = read_source(path, MAX_FILE_BYTES)
            except SourceSkipped as error:
                warnings.append(f"Skipped {error} file: {relative}")
                continue
            except (OSError, UnicodeError):
                warnings.append(f"Could not read file: {relative}")
                continue
            block_comment = False
            for number, line in enumerate(content.splitlines(), 1):
                text = line.lstrip()
                if block_comment:
                    if "*/" not in text:
                        continue
                    text = text.split("*/", 1)[1].lstrip()
                    block_comment = False
                if text.startswith("/*"):
                    if "*/" not in text[2:]:
                        block_comment = True
                        continue
                    text = text.split("*/", 1)[1].lstrip()
                if text.startswith(("//", "#", "*", "<!--")):
                    continue
                report_text = (
                    without_js_line_comment(text)
                    if path.suffix.lower() in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}
                    else text
                )
                for kind, pattern in PATTERNS.items():
                    candidate = (
                        report_text if kind in {"ad_report_hint", "ad_script_hint"} else text
                    )
                    if pattern.search(candidate):
                        signals.append({"kind": kind, "file": relative, "line": number})
    return {
        "schema_version": 1,
        "signals": signals,
        "warnings": sorted(warnings),
        "runtime": "UNKNOWN",
        "policy_compliance": "UNKNOWN",
        "scope": "selected static source hints, not proof of execution or absence",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        result = scan(args.project)
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
