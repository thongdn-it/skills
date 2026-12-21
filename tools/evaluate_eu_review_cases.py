"""Route synthetic EU review cases to questions for a human reviewer.

This exercise uses stipulated facts. It cannot determine legal compliance,
national law, service classification or whether evidence is truthful.
"""

from __future__ import annotations

import json
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "resources/policy/ads/eu-review-cases.json"
FIELDS = frozenset(
    {
        "personal_data",
        "determines_purposes_means",
        "jointly_determines_purposes_means",
        "processes_on_instructions",
        "establishment_context",
        "eu_offer",
        "eu_monitoring",
        "public_international_law",
        "terminal_access",
        "epd_service_context",
        "transmission_only",
        "strictly_necessary",
        "consent_basis",
        "direct_child_service",
        "below_national_consent_age",
        "online_platform",
        "dsa_eu_recipient",
        "section3_exempt",
        "very_large_platform",
        "ad_display",
        "profiling",
        "special_category",
        "minor_reasonable_certainty",
    }
)


def all_of(*values: bool | None) -> bool | None:
    if False in values:
        return False
    return None if None in values else True


def any_of(*values: bool | None) -> bool | None:
    if True in values:
        return True
    return None if None in values else False


def negate(value: bool | None) -> bool | None:
    return None if value is None else not value


def review(facts: dict) -> dict[str, str]:
    if not isinstance(facts, dict) or not set(facts) <= FIELDS:
        raise ValueError("unknown fact field")
    if any(value is not None and type(value) is not bool for value in facts.values()):
        raise ValueError("facts must be true, false or null")
    f = {name: facts.get(name) for name in FIELDS}
    if f["personal_data"] is False and (f["profiling"] is True or f["special_category"] is True):
        raise ValueError("profiling and special-category data require personal data")
    gdpr = all_of(
        f["personal_data"],
        any_of(
            f["establishment_context"], f["eu_offer"], f["eu_monitoring"],
            f["public_international_law"],
        ),
    )
    dsa = all_of(
        f["dsa_eu_recipient"],
        f["online_platform"],
        any_of(negate(f["section3_exempt"]), f["very_large_platform"]),
        f["ad_display"],
    )
    controller = all_of(
        gdpr, any_of(f["determines_purposes_means"], f["jointly_determines_purposes_means"])
    )
    checks = {
        "gdpr_scope": gdpr,
        "controller_role": controller,
        "joint_controller_role": all_of(gdpr, f["jointly_determines_purposes_means"]),
        "processor_role": all_of(gdpr, f["processes_on_instructions"]),
        "gdpr_child_consent": all_of(
            controller, f["consent_basis"], f["direct_child_service"],
            f["below_national_consent_age"],
        ),
        "terminal_consent": all_of(
            f["terminal_access"], f["epd_service_context"], negate(f["transmission_only"]),
            negate(f["strictly_necessary"]),
        ),
        "dsa_ad_transparency": dsa,
        "dsa_sensitive_profiling": all_of(
            dsa, f["personal_data"], f["profiling"], f["special_category"]
        ),
        "dsa_minor_profiling": all_of(
            dsa, f["personal_data"], f["profiling"], f["minor_reasonable_certainty"]
        ),
    }
    return {
        name: "REVIEW" if value is True else "UNKNOWN" if value is None else "NO_TRIGGER_ON_FACTS"
        for name, value in checks.items()
    }


def load_cases() -> list[dict]:
    fixture = json.loads(CASES.read_text(encoding="utf-8"))
    defaults = fixture["defaults"]
    if not isinstance(defaults, dict) or not isinstance(fixture["cases"], list):
        raise ValueError("invalid fixture")
    if any(type(case.get("use_defaults", True)) is not bool for case in fixture["cases"]):
        raise ValueError("use_defaults must be boolean")
    return [
        {
            **case,
            "facts": {**(defaults if case.get("use_defaults", True) else {}), **case["facts"]},
        }
        for case in fixture["cases"]
    ]


def main() -> int:
    cases = load_cases()
    failures = [case["id"] for case in cases if review(case["facts"]) != case["expected"]]
    print(json.dumps({"cases": len(cases), "mismatches": failures}, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
