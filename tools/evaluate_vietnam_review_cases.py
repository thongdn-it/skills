"""Evaluate stipulated observations for Vietnam advertising review exercises.

Outputs describe a test condition or a question for a reviewer. They do not
establish legal applicability or compliance. All facts must come from the
reviewer, including jurisdiction and role applicability.

The takedown check models Decree 342 Article 18(2), including the verified
request channel. The takedown_law check models the separate Article 23(7)
authority trigger. Neither establishes that an actual request is valid.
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
    "ad_displayed",
    "clearly_distinguished",
    "national_security",
    "timely_response",
}
NUMBER_FIELDS = {"close_interactions", "wait_seconds", "response_hours"}
CHECKS = {
    "classification",
    "close_static",
    "close_video",
    "report",
    "takedown",
    "takedown_law",
    "children",
    "restricted",
    "landing",
    "data",
    "identification",
    "urgent_takedown",
}
SCOPE_FIELDS = {"in_vietnam_scope", "role_in_scope"}
NONFIXED_FIELDS = {"nonfixed_position_or_time", "obscures_main_content", "interrupts_access"}
AUTHORITY_FIELDS = {"authority_verified", "request_received", "request_channel_valid"}
ALLOWED_FIELDS = {
    "classification": NONFIXED_FIELDS,
    "close_static": NONFIXED_FIELDS
    | {"close_visible", "fake_close", "close_interactions", "wait_seconds"},
    "close_video": NONFIXED_FIELDS
    | {"close_visible", "fake_close", "close_interactions", "wait_seconds"},
    "report": NONFIXED_FIELDS
    | {
        "report_route",
        "report_guidance",
        "decline_route",
        "intake_observed",
        "handling_observed",
        "feedback_observed",
    },
    "takedown": AUTHORITY_FIELDS | {"removed_or_blocked", "response_hours"},
    "takedown_law": {
        "authority_verified", "request_received", "removed_or_blocked", "response_hours"
    },
    "urgent_takedown": AUTHORITY_FIELDS
    | {"national_security", "removed_or_blocked", "response_hours", "timely_response"},
    "children": {"child_audience"},
    "restricted": {"regulated_product", "prohibited_product"},
    "data": {"personal_data"},
    "identification": {"ad_displayed", "clearly_distinguished"},
    "landing": {"destination_matches", "redirect_reviewed"},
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
    if not set(facts) <= SCOPE_FIELDS | ALLOWED_FIELDS[check]:
        raise ValueError("fact does not apply to this check")
    for key, value in facts.items():
        if value is None:
            continue
        if key in BOOL_FIELDS and type(value) is not bool:
            raise ValueError("boolean fact required")
        if key in NUMBER_FIELDS and (
            type(value) not in (int, float) or not 0 <= value < float("inf")
        ):
            raise ValueError("finite nonnegative number required")
        if key == "close_interactions" and type(value) is not int:
            raise ValueError("interaction count must be an integer")
    f = facts.get
    nonfixed = conjunction(
        f("nonfixed_position_or_time"), f("obscures_main_content"), f("interrupts_access")
    )
    products = (f("regulated_product"), f("prohibited_product"))
    restricted = True if True in products else (None if None in products else False)
    trigger = conjunction(
        f("authority_verified"), f("request_received"), f("request_channel_valid")
    )
    preconditions = {
        "classification": nonfixed,
        "close_static": nonfixed,
        "close_video": nonfixed,
        "report": nonfixed,
        "takedown": trigger,
        "takedown_law": conjunction(f("authority_verified"), f("request_received")),
        "urgent_takedown": conjunction(trigger, f("national_security")),
        "children": f("child_audience"),
        "restricted": restricted,
        "data": f("personal_data"),
        "identification": f("ad_displayed"),
        "landing": True,
    }
    scope = conjunction(f("in_vietnam_scope"), f("role_in_scope"), preconditions[check])
    if scope is None:
        return "UNKNOWN"
    if not scope:
        return "OUTSIDE_TEST_SCOPE"
    if check == "classification":
        return "REVIEW_NONFIXED"
    if check == "restricted":
        if f("prohibited_product") is True:
            return "PROHIBITED_PRODUCT_REVIEW"
        if f("regulated_product") is True and f("prohibited_product") is False:
            return "REGULATED_PRODUCT_REVIEW"
        return "SPECIALIST_REVIEW"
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
    elif check in {"takedown", "takedown_law", "urgent_takedown"}:
        hours = f("response_hours")
        result = conjunction(
            f("removed_or_blocked"),
            None if hours is None else hours <= 24,
            f("timely_response") if check == "urgent_takedown" else True,
        )
    elif check == "identification":
        result = f("clearly_distinguished")
    elif check == "landing":
        result = conjunction(f("destination_matches"), f("redirect_reviewed"))
    else:
        return "SPECIALIST_REVIEW"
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
