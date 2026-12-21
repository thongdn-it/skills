"""Check or apply an explicitly authorized patch to existing tracked files.

The caller must authenticate the user's scope independently. A scope file or
the --apply flag does not establish authorization.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from change_scope import ID, Edit, TrustedScope, assess, safe_relative_path
from scan_signals import scan

MAX_PATCH = 1_000_000
PORTABLE_PATH = re.compile(r"[A-Za-z0-9_./ -]+\Z")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate scope key")
        result[key] = value
    return result


def validate_scope(spec):
    """Reject malformed scope data before converting collections to sets."""
    if not isinstance(spec, dict):
        raise ValueError("scope must be an object")
    for key in ("branch", "base_commit"):
        if not isinstance(spec.get(key), str) or not spec[key]:
            raise ValueError("invalid scope revision")
    for key in ("approved_ids", "excluded_ids"):
        values = spec.get(key)
        if not isinstance(values, list) or any(
            not isinstance(value, str) or not ID.fullmatch(value) for value in values
        ):
            raise ValueError("invalid scope IDs")
        if len(values) != len(set(values)):
            raise ValueError("duplicate scope IDs")
    for key in ("approved_pairs", "edits"):
        values = spec.get(key)
        if not isinstance(values, list) or not values:
            raise ValueError("invalid scope pairs")
        for value in values:
            if (
                not isinstance(value, dict)
                or set(value) != {"finding_id", "path"}
                or not isinstance(value["finding_id"], str)
                or not ID.fullmatch(value["finding_id"])
                or not safe_relative_path(value["path"])
            ):
                raise ValueError("invalid scope pair")
        if len(values) != len({(value["finding_id"], value["path"]) for value in values}):
            raise ValueError("duplicate scope pairs")


def git(root, *args, data=None, check=True):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    return subprocess.run(
        ["git", "-c", "core.fsmonitor=false", *args], cwd=root, input=data,
        capture_output=True, check=check, env=env,
    )


def prepare(root: Path, patch: bytes, spec: dict):
    validate_scope(spec)
    root = root.resolve()
    if not root.is_dir() or not patch or len(patch) > MAX_PATCH or b"\0" in patch:
        raise ValueError("invalid project or patch")
    top = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel").stdout).strip()).resolve()
    if top != root:
        raise ValueError("project must be the repository root")
    branch = os.fsdecode(git(root, "symbolic-ref", "--short", "HEAD").stdout).strip()
    commit = os.fsdecode(git(root, "rev-parse", "HEAD").stdout).strip()
    if git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all").stdout:
        raise ValueError("worktree must be clean")

    pairs = frozenset((p["finding_id"], p["path"]) for p in spec["approved_pairs"])
    scope = TrustedScope(
        branch=spec["branch"], base_commit=spec["base_commit"],
        approved_ids=frozenset(spec["approved_ids"]),
        excluded_ids=frozenset(spec["excluded_ids"]),
        allowed_paths=frozenset(path for _, path in pairs), approved_pairs=pairs,
    )
    edits = tuple(Edit(e["finding_id"], e["path"]) for e in spec["edits"])
    decision = assess("scoped_edit", branch, commit, edits, scope)
    if not decision.scope_matches:
        raise ValueError("scope does not match current Git state or requested edits")
    summary = git(root, "apply", "--summary", "-", data=patch).stdout
    if summary:
        raise ValueError("only modifications to existing files are supported")
    stats = git(root, "apply", "--numstat", "-z", "-", data=patch).stdout
    paths = set()
    for record in stats.split(b"\0"):
        if not record:
            continue
        added, removed, raw = record.split(b"\t", 2)
        path = os.fsdecode(raw)
        if (
            not added.isdigit() or not removed.isdigit()
            or not safe_relative_path(path) or not PORTABLE_PATH.fullmatch(path)
        ):
            raise ValueError("binary or unsupported path")
        target = root / path
        if not target.is_file() or target.resolve() != target:
            raise ValueError("file missing or symlinked")
        entry = git(root, "ls-files", "--stage", "--", path).stdout
        if not entry.startswith((b"100644 ", b"100755 ")) or len(entry.splitlines()) != 1:
            raise ValueError("file must be a tracked regular file")
        paths.add(path)
    if not paths or paths != {edit.path for edit in edits}:
        raise ValueError("patch paths do not match scoped edits")
    git(root, "apply", "--check", "--whitespace=error-all", "-", data=patch)
    return root, branch, commit, sorted(paths)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--scope", required=True, type=Path)
    parser.add_argument("--patch", required=True, type=Path)
    parser.add_argument("--apply", action="store_true", help="Only after user authorization")
    args = parser.parse_args()
    try:
        patch = args.patch.read_bytes()
        spec = json.loads(args.scope.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        root, branch, commit, paths = prepare(args.project, patch, spec)
        result = {"branch": branch, "base_commit": commit, "paths": paths, "applied": False}
        if args.apply:
            git(root, "apply", "--whitespace=error-all", "-", data=patch)
            result["applied"] = True
            try:
                result["reaudit"] = scan(root)
            except (OSError, ValueError):
                result["reaudit"] = {"status": "NOT_RUN"}
            result["test_status"] = "NOT_RUN"
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError):
        print("Patch rejected or inputs invalid; inspect state privately.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
