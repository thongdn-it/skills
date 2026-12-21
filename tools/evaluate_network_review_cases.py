"""Triage stipulated network observations without claiming account compliance."""

from __future__ import annotations

import json
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "resources/policy/ads/network-review-cases.json"
NETWORKS = {"AdMob", "AdSense", "GAM", "Adsterra"}
CATEGORIES = {"adult", "gambling", "scam", "high_risk_finance", "redirect"}
BRANCHES = {"primary", "no_fill", "error", "fallback"}
FACTS = {
    "block_expected",
    "effective_block",
    "category_delivered",
    "destination_matches",
    "redirect_reviewed",
}


def evaluate(case: dict) -> str:
    if (
        case.get("network") not in NETWORKS
        or case.get("category") not in CATEGORIES
        or case.get("branch") not in BRANCHES
    ):
        raise ValueError("unknown network, category or branch")
    facts = case.get("facts")
    if not isinstance(facts, dict) or not set(facts) <= FACTS:
        raise ValueError("invalid facts")
    allowed = (
        {"destination_matches", "redirect_reviewed"}
        if case["category"] == "redirect"
        else {"block_expected", "effective_block", "category_delivered"}
    )
    if not set(facts) <= allowed:
        raise ValueError("fact does not apply to this category")
    if any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError("facts must be boolean or null")
    if case["category"] == "redirect":
        if facts.get("redirect_reviewed") is not True:
            return "UNKNOWN"
        if facts.get("destination_matches") is False:
            return "REVIEW_DESTINATION_MISMATCH"
        if facts.get("destination_matches") is None:
            return "UNKNOWN"
        return "DESTINATION_OBSERVED"
    if facts.get("block_expected") is None:
        return "UNKNOWN"
    if facts["block_expected"] is False:
        return "REVIEW_POLICY_SCOPE"
    if facts.get("category_delivered") is True:
        return "REVIEW_CATEGORY_DELIVERED"
    if facts.get("effective_block") is False:
        return "REVIEW_SETTING_MISMATCH"
    if facts.get("effective_block") is None:
        return "UNKNOWN"
    return "SETTING_OBSERVED_DELIVERY_UNVERIFIED"


def load_cases() -> list[dict]:
    return json.loads(CASES.read_text(encoding="utf-8"))["cases"]


def main() -> int:
    cases = load_cases()
    failures = [c["id"] for c in cases if evaluate(c) != c["expected"]]
    print(json.dumps({"cases": len(cases), "mismatches": failures}, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
