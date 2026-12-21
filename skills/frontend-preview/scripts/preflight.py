"""Check a proposed preview plan locally. Never deploys or reads secret values."""

import argparse
import json
import re
from pathlib import Path


def validate(plan: dict, authorized: bool) -> list[str]:
    errors = []
    if not authorized:
        errors.append("preview authorization required")
    if plan.get("target") != "preview":
        errors.append("target must be preview")
    if plan.get("provider") not in ("vercel", "cloudflare-pages", "cloudflare-workers"):
        errors.append("unsupported provider")
    if not re.fullmatch(r"[0-9a-f]{40}", str(plan.get("commit", ""))):
        errors.append("full commit SHA required")
    for key in ("account", "project", "root"):
        if not isinstance(plan.get(key), str) or not plan[key].strip():
            errors.append(f"{key} required")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--authorized", action="store_true", help="Confirm preview permission")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text())
        if not isinstance(plan, dict):
            raise ValueError("plan must be an object")
    except (OSError, ValueError) as exc:
        print(f"Invalid plan: {exc}")
        return 2
    errors = validate(plan, args.authorized)
    if errors:
        for error in errors:
            print(error)
    else:
        print("Preview plan complete; verify provider access separately.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
