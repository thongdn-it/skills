"""Run available read-only prototypes and disclose every unperformed audit step."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROJECT_MODES = {
    "quick-audit",
    "full-audit",
    "pre-release",
    "ux-review",
    "placement-plan",
    "re-audit",
}
MODES = PROJECT_MODES | {"revenue-review", "policy-update"}
NOT_RUN = {
    "quick-audit": ["runtime ads and consent", "legal review", "independent review"],
    "full-audit": [
        "runtime ads and consent",
        "current policy applicability",
        "revenue and UX evidence",
        "independent review",
    ],
    "pre-release": [
        "release gates and approval",
        "device and host tests",
        "current policy applicability",
        "independent review",
    ],
    "revenue-review": [
        "source reconciliation",
        "UX guardrails",
        "forecast or experiment",
        "independent review",
    ],
    "ux-review": [
        "rendered UX and accessibility",
        "runtime placement behavior",
        "user research",
        "independent review",
    ],
    "placement-plan": [
        "placement recommendations",
        "policy and UX review",
        "revenue experiment",
        "independent review",
    ],
    "re-audit": ["previous finding comparison", "fix verification", "independent review"],
    "policy-update": [
        "fetch current sources",
        "legal applicability and review",
        "policy integration",
        "independent review",
    ],
}


def run_json(script: Path, *args: str) -> dict:
    result = subprocess.run(
        [sys.executable, str(script), *args], capture_output=True, text=True, check=True
    )
    output = json.loads(result.stdout)
    if not isinstance(output, dict):
        raise ValueError("prototype output must be an object")
    return output


def run(mode: str, project: Path | None = None, metrics: Path | None = None) -> dict:
    if mode not in MODES:
        raise ValueError("unsupported mode")
    if mode in PROJECT_MODES and (project is None or not project.is_dir()):
        raise ValueError("project directory required for selected mode")
    if mode not in PROJECT_MODES and project is not None:
        raise ValueError("project directory is not used by selected mode")
    if mode != "revenue-review" and metrics is not None:
        raise ValueError("metrics are only used by revenue-review")
    checks = []
    unperformed = list(NOT_RUN[mode])
    if mode in PROJECT_MODES:
        platform = run_json(HERE / "detect_platforms.py", str(project))
        signals = run_json(HERE / "scan_signals.py", str(project))
        checks.append({"step": "static_platform_hints", "status": "COMPLETED", "result": platform})
        checks.append({"step": "static_ad_hints", "status": "COMPLETED", "result": signals})
    elif mode == "revenue-review":
        if metrics is None:
            unperformed.insert(0, "historical metrics: no input provided")
        else:
            result = run_json(HERE / "revenue_metrics.py", str(metrics))
            checks.append({"step": "historical_metrics", "status": "COMPLETED", "result": result})
    elif mode == "policy-update":
        subprocess.run(
            [sys.executable, str(ROOT / "tools/validate_policy_rules.py")],
            capture_output=True,
            text=True,
            check=True,
        )
        checks.append({"step": "draft_policy_structure_only", "status": "COMPLETED"})
    return {
        "schema_version": 1,
        "mode": mode,
        "assessment": "INCOMPLETE",
        "checks": checks,
        "not_run": unperformed,
        "compliance": "UNKNOWN",
        "external_writes": False,
        "release_approved": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=sorted(MODES))
    parser.add_argument("--project", type=Path)
    parser.add_argument("--metrics", type=Path)
    args = parser.parse_args()
    try:
        output = run(args.mode, args.project, args.metrics)
    except (OSError, ValueError, subprocess.CalledProcessError):
        print(
            "Could not complete requested prototype checks; inspect inputs privately",
            file=sys.stderr,
        )
        return 2
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
