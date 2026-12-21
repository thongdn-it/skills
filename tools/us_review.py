"""Route California threshold and US advertising reviews on stipulated facts."""

from math import isfinite

from .evaluate_eu_review_cases import all_of, any_of, negate


def california_threshold(year, revenue=None, consumers_or_households=None, sale_share_percent=None):
    """Return the threshold test only. None means an unknown input."""
    if type(year) is not int:
        raise ValueError("year must be an integer")
    for value in (revenue, consumers_or_households, sale_share_percent):
        if value is not None and (
            type(value) not in (int, float)
            or (type(value) is float and not isfinite(value))
            or value < 0
        ):
            raise ValueError("values must be nonnegative numbers or null")
    if sale_share_percent is not None and sale_share_percent > 100:
        raise ValueError("percentage cannot exceed 100")
    if (
        consumers_or_households is not None
        and int(consumers_or_households) != consumers_or_households
    ):
        raise ValueError("count must be a whole number")
    limits = {2025: 26_625_000, 2026: 26_625_000, 2027: 28_488_750, 2028: 28_488_750}
    if year not in limits:
        return "UNKNOWN"
    tests = (
        None if revenue is None else revenue > limits[year],
        None if consumers_or_households is None else consumers_or_households >= 100_000,
        None if sale_share_percent is None else sale_share_percent >= 50,
    )
    result = any_of(*tests)
    return "UNKNOWN" if result is None else "THRESHOLD_MET" if result else "THRESHOLD_NOT_MET"


FIELDS = frozenset(
    {
        "coppa_scope",
        "under_13_collection",
        "third_party_targeted_disclosure",
        "disclosure_exception",
        "ca_scope",
        "sale_or_sharing",
        "gpc_received",
        "known_under_16",
        "affirmative_authorization",
    }
)


def route(facts):
    if not isinstance(facts, dict) or not set(facts) <= FIELDS:
        raise ValueError("unknown fact field")
    if any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError("facts must be true, false or null")
    f = {key: facts.get(key) for key in FIELDS}
    child = all_of(f["coppa_scope"], f["under_13_collection"])
    ca_sale = all_of(f["ca_scope"], f["sale_or_sharing"])
    checks = {
        "coppa_notice_consent": child,
        "coppa_separate_consent_review": all_of(
            child, f["third_party_targeted_disclosure"], negate(f["disclosure_exception"])
        ),
        "ca_opt_out_signal_review": all_of(ca_sale, f["gpc_received"]),
        "ca_minor_authorization_gap": all_of(
            ca_sale, f["known_under_16"], negate(f["affirmative_authorization"])
        ),
    }
    return {
        key: "UNKNOWN" if value is None else "REVIEW" if value else "NO_TRIGGER_ON_FACTS"
        for key, value in checks.items()
    }


def colorado_scope(*, nexus=None, consumers=None, sale_benefit=None, biometric=None):
    """Route § 6-1-1304 scope prongs before exemptions and factual review.

    Consumers are Colorado residents acting in an individual or household context.
    The count is for the calendar year. Biometric processing is a separate prong.
    """
    for value in (nexus, sale_benefit, biometric):
        if value is not None and type(value) is not bool:
            raise ValueError("scope flags must be boolean or null")
    if consumers is not None and (type(consumers) is not int or consumers < 0):
        raise ValueError("consumers must be a nonnegative integer or null")
    volume = None if consumers is None else consumers >= 100_000
    sale_volume = None if consumers is None else consumers >= 25_000
    general = all_of(nexus, any_of(volume, all_of(sale_benefit, sale_volume)))
    biometric_scope = all_of(nexus, biometric)
    return {
        "general": "UNKNOWN" if general is None else "REVIEW" if general else "NO_TRIGGER_ON_FACTS",
        "biometric": (
            "UNKNOWN"
            if biometric_scope is None
            else "REVIEW"
            if biometric_scope
            else "NO_TRIGGER_ON_FACTS"
        ),
        "minors": "UNKNOWN" if nexus is None else "REVIEW" if nexus else "NO_TRIGGER_ON_FACTS",
    }
