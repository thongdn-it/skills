"""Check recorded release evidence. This command never publishes."""

import argparse
import json
from datetime import datetime
from pathlib import Path

PREPUBLISH = ("p0_review", "sandbox", "host_matrix", "ci", "security", "package", "naming_rights")


def blockers(manifest: dict, phase: str = "prepublish") -> list[str]:
    if phase not in ("prepublish", "postpublish"):
        raise ValueError("unknown phase")
    errors = []
    if manifest.get("schema_version") != "1.0":
        errors.append("unsupported manifest version")
    candidate = manifest.get("candidate_ref")
    if not candidate:
        errors.append("candidate_ref is required")
    for name in ("namespace", "copyright_holder"):
        if not manifest.get(name):
            errors.append(name + " is required")
    approval = manifest.get("owner_approval") or {}
    if not (
        approval.get("actor_type") == "human"
        and approval.get("scope") == "public_release"
        and approval.get("evidence")
        and candidate
        and approval.get("candidate_ref") == candidate
    ):
        errors.append("human approval for this candidate is required")
    try:
        at = datetime.fromisoformat(approval.get("at", ""))
        if at.tzinfo is None:
            raise ValueError
    except (ValueError, TypeError):
        errors.append("approval timestamp with offset is required")
    evidence = manifest.get("evidence") or {}
    required = PREPUBLISH + (("published_install",) if phase == "postpublish" else ())
    for gate in required:
        record = evidence.get(gate) or {}
        if not (
            record.get("status") == "verified"
            and record.get("ref")
            and candidate
            and record.get("candidate_ref") == candidate
        ):
            errors.append(gate + " evidence is missing or belongs to another candidate")
    if phase == "postpublish" and not manifest.get("published_ref"):
        errors.append("published_ref is required")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--phase", choices=("prepublish", "postpublish"), default="prepublish")
    args = parser.parse_args()
    try:
        errors = blockers(json.loads(args.manifest.read_text(encoding="utf-8")), args.phase)
    except (OSError, ValueError, AttributeError) as exc:
        print(json.dumps({"blocked": True, "errors": [str(exc)]}))
        return 2
    print(json.dumps({"blocked": bool(errors), "errors": errors}, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
