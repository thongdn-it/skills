"""Read-only platform hints from project manifests; no runtime conclusions."""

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
MAX_FILE_BYTES = 1_000_000
PACKAGE_HINTS = {
    "react": "React",
    "next": "Next.js",
    "vue": "Vue",
    "nuxt": "Nuxt",
    "react-native": "React Native",
    "expo": "Expo",
    "vite-plugin-pwa": "PWA",
    "@vite-pwa/nuxt": "PWA",
    "next-pwa": "PWA",
}


def scan(root: Path) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("project root must be a directory")
    signals = []
    warnings = []

    def add(framework: str, file: Path, line: int, signal: str) -> None:
        signals.append(
            {
                "framework": framework,
                "file": file.relative_to(root).as_posix(),
                "line": line,
                "signal": signal,
            }
        )

    def read(path: Path) -> str | None:
        relative = path.relative_to(root).as_posix()
        try:
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                warnings.append(f"Skipped symlink or out-of-root file: {relative}")
                return None
            return read_source(path, MAX_FILE_BYTES)
        except SourceSkipped as error:
            warnings.append(f"Skipped {error} file: {relative}")
            return None
        except (OSError, UnicodeError):
            warnings.append(f"Could not read file: {relative}")
            return None

    def on_walk_error(_error: OSError) -> None:
        warnings.append("Could not inspect one or more project directories")

    for parent, dirs, files in os.walk(root, followlinks=False, onerror=on_walk_error):
        directory = Path(parent)
        dirs[:] = sorted(
            d
            for d in dirs
            if d not in SKIP_DIRS and not d.startswith(".") and not (directory / d).is_symlink()
        )
        for filename in sorted(files):
            path = directory / filename
            if filename not in {
                "package.json",
                "pubspec.yaml",
                "AndroidManifest.xml",
                "build.gradle",
                "build.gradle.kts",
                "Podfile",
                "project.pbxproj",
                "manifest.webmanifest",
                "manifest.json",
            }:
                continue
            content = read(path)
            if content is None:
                continue
            lines = content.splitlines()
            if filename == "package.json":
                try:
                    data = json.loads(content)
                except (json.JSONDecodeError, RecursionError):
                    warnings.append(
                        f"Invalid package manifest: {path.relative_to(root).as_posix()}"
                    )
                    continue
                if not isinstance(data, dict):
                    warnings.append(
                        f"Invalid package manifest: {path.relative_to(root).as_posix()}"
                    )
                    continue
                dependencies = {}
                for field in (
                    "dependencies",
                    "devDependencies",
                    "peerDependencies",
                    "optionalDependencies",
                ):
                    value = data.get(field, {})
                    if isinstance(value, dict):
                        dependencies.update(value)
                for package, label in PACKAGE_HINTS.items():
                    if package in dependencies:
                        pattern = re.compile(r'"' + re.escape(package) + r'"\s*:')
                        line = next(
                            (i for i, text in enumerate(lines, 1) if pattern.search(text)), 1
                        )
                        add(label, path, line, f"dependency:{package}")
            elif filename in {"manifest.webmanifest", "manifest.json"}:
                try:
                    manifest = json.loads(content)
                except (json.JSONDecodeError, RecursionError):
                    if filename == "manifest.webmanifest":
                        relative = path.relative_to(root).as_posix()
                        warnings.append(f"Invalid web manifest: {relative}")
                    continue
                display = manifest.get("display") if isinstance(manifest, dict) else None
                if display in ("standalone", "fullscreen", "minimal-ui") and (
                    filename == "manifest.webmanifest"
                    or "start_url" in manifest
                    or "name" in manifest
                    or "short_name" in manifest
                ):
                    line = next((i for i, text in enumerate(lines, 1) if '"display"' in text), 1)
                    add("PWA", path, line, "web-app-manifest")
            elif filename == "pubspec.yaml":
                for i, text in enumerate(lines, 1):
                    if re.match(r"^\s+flutter\s*:\s*(?:#.*)?$", text):
                        add("Flutter", path, i, "flutter-dependency")
                        break
            elif filename == "AndroidManifest.xml":
                for i, text in enumerate(lines, 1):
                    if re.search(r"<manifest(?:\s|>)", text):
                        add("Android native", path, i, "android-manifest")
                        break
            elif filename in {"build.gradle", "build.gradle.kts"}:
                for i, text in enumerate(lines, 1):
                    if not text.lstrip().startswith("//") and "com.android.application" in text:
                        add("Android native", path, i, "android-application-plugin")
                        break
            elif filename == "Podfile":
                for i, text in enumerate(lines, 1):
                    if re.match(r"^\s*platform\s*\(?\s*:ios\b", text):
                        add("iOS native", path, i, "cocoapods-ios-platform")
                        break
            elif filename == "project.pbxproj" and path.parent.name.endswith(".xcodeproj"):
                add("iOS native", path, 1, "xcode-project")
    return {
        "schema_version": 1,
        "signals": sorted(signals, key=lambda x: (x["framework"], x["file"], x["line"])),
        "warnings": sorted(warnings),
        "unknowns": [
            "market",
            "audience_age",
            "free_or_pro_tier",
            "remote_config_values",
            "runtime_ad_behavior",
            "policy_compliance",
        ],
        "scope": "static manifest hints; not proof of runtime behavior or complete coverage",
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
