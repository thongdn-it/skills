"""Evaluate stipulated observations for Vietnam advertising review exercises.

Outputs describe a test condition or a question for a reviewer. They do not
establish legal applicability or compliance. All facts must come from the
reviewer, including jurisdiction and role applicability.
"""

from __future__ import annotations

import json
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "resources/policy/ads/vietnam-review-cases.json"
BOOL_FIELDS = {
    "in_vietnam_scope",
    "role_in_scope",
    "nonfixed_position_or_time",
    "obscures_main_content",
    "interrupts_access",
    "close_visible",
    "fake_close",
    "report_route",
    "report_guidance",
    "decline_route",
    "intake_observed",
    "handling_observed",
    "feedback_observed",
    "authority_verified",
    "request_received",
    "request_channel_valid",
    "removed_or_blocked",
    "child_audience",
    "regulated_product",
    "prohibited_product",
    "destination_matches",
    "redirect_reviewed",
    "personal_data",
}
NUMBER_FIELDS = {"close_interactions", "wait_seconds", "response_hours"}
CHECKS = {
    "classification",
    "close_static",
    "close_video",
    "report",
    "takedown",
    "children",
    "restricted",
    "landing",
    "data",
}


def conjunction(*values: bool | None) -> bool | None:
    if False in values:
        return False
    return None if None in values else True


def evaluate(check: str, facts: dict) -> str:
    if check not in CHECKS or not isinstance(facts, dict):
        raise ValueError("unknown check or invalid facts")
    if not set(facts) <= BOOL_FIELDS | NUMBER_FIELDS:
        raise ValueError("unknown fact")
    for key, value in facts.items():
        if value is None:
            continue
        if key in BOOL_FIELDS and type(value) is not bool:
            raise ValueError("boolean fact required")
        if key in NUMBER_FIELDS and (
            type(value) not in (int, float) or not 0 <= value < float("inf")
        ):
            raise ValueError("finite nonnegative number required")
        if key == "close_interactions" and value is not None and type(value) is not int:
            raise ValueError("interaction count must be an integer")
    f = facts.get
    scope = conjunction(f("in_vietnam_scope"), f("role_in_scope"))
    if scope is None:
        return "UNKNOWN"
    if not scope:
        return "OUTSIDE_TEST_SCOPE"
    nonfixed = conjunction(
        f("nonfixed_position_or_time"), f("obscures_main_content"), f("interrupts_access")
    )
    if check == "classification":
        return (
            "UNKNOWN"
            if nonfixed is None
            else ("REVIEW_NONFIXED" if nonfixed else "OUTSIDE_TEST_SCOPE")
        )
    if check in {"close_static", "close_video", "report"}:
        if nonfixed is None:
            return "UNKNOWN"
        if not nonfixed:
            return "OUTSIDE_TEST_SCOPE"
    if check in {"close_static", "close_video"}:
        wait = f("wait_seconds")
        timing = None if wait is None else (wait == 0 if check == "close_static" else wait <= 5)
        interactions = f("close_interactions")
        one = None if interactions is None else interactions == 1
        fake = f("fake_close")
        result = conjunction(f("close_visible"), None if fake is None else not fake, one, timing)
    elif check == "report":
        result = conjunction(
            f("report_route"),
            f("report_guidance"),
            f("decline_route"),
            f("intake_observed"),
            f("handling_observed"),
            f("feedback_observed"),
        )
    elif check == "takedown":
        trigger = conjunction(
            f("authority_verified"), f("request_received"), f("request_channel_valid")
        )
        if trigger is None:
            return "UNKNOWN"
        if not trigger:
            return "OUTSIDE_TEST_SCOPE"
        hours = f("response_hours")
        result = conjunction(f("removed_or_blocked"), None if hours is None else hours <= 24)
    elif check == "landing":
        result = conjunction(f("destination_matches"), f("redirect_reviewed"))
    else:
        if check == "restricted":
            products = (f("regulated_product"), f("prohibited_product"))
            value = True if True in products else (None if None in products else False)
        else:
            value = f({"children": "child_audience", "data": "personal_data"}[check])
        return (
            "UNKNOWN" if value is None else ("SPECIALIST_REVIEW" if value else "OUTSIDE_TEST_SCOPE")
        )
    return (
        "UNKNOWN"
        if result is None
        else ("MEETS_TEST_CONDITION" if result else "MISSES_TEST_CONDITION")
    )


def load_cases() -> list[dict]:
    return json.loads(CASES.read_text(encoding="utf-8"))["cases"]


def main() -> int:
    cases = load_cases()
    failures = [c["id"] for c in cases if evaluate(c["check"], c["facts"]) != c["expected"]]
    print(json.dumps({"cases": len(cases), "mismatches": failures}, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
