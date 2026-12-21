"""Collect local evidence for an Ads Audit. Never execute project code."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import detect_platforms
import revenue_metrics
import scan_signals

CHECKS = {
    "quick-audit": ["Inspect the strongest static hints in context."],
    "full-audit": [
        "Review consent and SDK lifecycle on test devices.",
        "Review policy applicability, rendered UX and historical revenue.",
    ],
    "pre-release": [
        "Verify release gates and supported devices with test ads.",
        "Review consent, offline and no-fill behavior and rollback.",
        "Obtain separate release approval.",
    ],
    "ux-review": [
        "Inspect rendered placements and accessibility across viewports.",
        "Check proximity to controls, close behavior, latency and no-fill.",
    ],
    "placement-plan": [
        "Map user journeys and propose placements with policy and UX evidence.",
        "Define measurable guardrails, experiment and rollback.",
    ],
    "re-audit": [
        "Inspect changed evidence for each prior finding on the same scope.",
        "Verify fixes with relevant tests; a missing static hint is not a fix.",
    ],
    "revenue-review": [
        "Reconcile source totals, time windows, currency and denominators.",
        "Compare UX guardrails before proposing an experiment.",
    ],
    "policy-update": [
        "Reopen official sources and record provision, version and review date.",
        "Verify scope, exceptions and reviewer; keep unknowns unverified.",
    ],
}
PROJECT_MODES = set(CHECKS) - {"revenue-review", "policy-update"}


def hint_id(signal):
    key = f'{signal["kind"]}\0{signal["file"]}\0{signal["line"]}'
    return "HINT-" + hashlib.sha256(key.encode()).hexdigest()[:16].upper()


def compare(previous, current):
    if previous.get("schema_version") != 1 or not isinstance(previous.get("hints"), list):
        raise ValueError("previous report must contain schema_version 1 and hints")
    def ids(hints):
        result = set()
        for hint in hints:
            if not isinstance(hint, dict) or not isinstance(hint.get("id"), str):
                raise ValueError("invalid hint")
            value = hint["id"]
            if re.fullmatch(r"[0-9a-f]{16}", value):
                value = "HINT-" + value.upper()
            result.add(value)
        return result
    before, after = ids(previous["hints"]), ids(current)
    return {
        "still_observed": sorted(before & after),
        "newly_observed": sorted(after - before),
        "no_longer_observed": sorted(before - after),
        "fix_status": "UNVERIFIED",
    }


def run(mode, project=None, metrics=None, previous=None):
    if mode not in CHECKS:
        raise ValueError("unsupported mode")
    if mode in PROJECT_MODES and (project is None or not project.is_dir()):
        raise ValueError("project directory required")
    if mode not in PROJECT_MODES and project is not None:
        raise ValueError("project not applicable")
    if metrics is not None and mode != "revenue-review":
        raise ValueError("metrics only apply to revenue-review")
    if previous is not None and mode != "re-audit":
        raise ValueError("previous report only applies to re-audit")
    report = {
        "schema_version": 1, "mode": mode, "assessment": "INCOMPLETE",
        "compliance": "UNKNOWN", "release_approved": False,
        "external_writes": False, "review_required": list(CHECKS[mode]),
        "hints": [], "warnings": [],
    }
    if mode in PROJECT_MODES:
        platforms = detect_platforms.scan(project)
        ads = scan_signals.scan(project)
        report["platforms"] = platforms["signals"]
        report["hints"] = [dict(s, id=hint_id(s)) for s in ads["signals"]]
        report["warnings"] = platforms["warnings"] + ads["warnings"]
        if mode == "re-audit":
            if previous is None:
                report["review_required"].append("Supply the previous report for comparison.")
            else:
                old = json.loads(
                    previous.read_text(encoding="utf-8"),
                    object_pairs_hook=revenue_metrics.unique_object,
                )
                report["comparison"] = compare(old, report["hints"])
                report["review_required"].append(
                    "Confirm identical project scope; moved lines change hint IDs."
                )
    if mode == "revenue-review":
        if metrics is None:
            report["review_required"].append("Supply a local historical metrics JSON file.")
        else:
            report["metrics"] = revenue_metrics.calculate(
                json.loads(
                    metrics.read_text(encoding="utf-8"),
                    object_pairs_hook=revenue_metrics.unique_object,
                )
            )
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=sorted(CHECKS))
    parser.add_argument("--project", type=Path)
    parser.add_argument("--metrics", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    try:
        report = run(args.mode, args.project, args.metrics, args.previous)
    except (OSError, ValueError, ArithmeticError, AttributeError):
        print("Could not complete local checks; inspect inputs privately.", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
