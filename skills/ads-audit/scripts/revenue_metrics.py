"""Calculate explicitly scoped historical metrics; never forecast or convert currency."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import UTC
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation, localcontext
from pathlib import Path

COUNT_FIELDS = {
    "requests",
    "matched_requests",
    "impressions",
    "pageviews",
    "active_users",
    "measurable_impressions",
    "viewable_impressions",
    "affiliate_clicks",
    "affiliate_conversions",
    "cohort_users",
    "cohort_observed_days",
}
MONEY_FIELDS = {"ad_revenue", "affiliate_revenue", "cohort_revenue", "cohort_net_revenue"}
FIELDS = COUNT_FIELDS | MONEY_FIELDS | {"period_type", "cohort_lifetime_complete"}
CURRENCY = re.compile(r"[A-Z]{3}\Z")
MAX_MONEY = Decimal("1000000000000000000")


def unique_object(pairs):
    """Reject ambiguous JSON objects before any metric is calculated."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def parse_input(data: object) -> dict:
    if not isinstance(data, dict) or set(data) - FIELDS:
        raise ValueError("input must be an object with recognized fields")
    result = {}
    for field in COUNT_FIELDS:
        value = data.get(field)
        if value is not None and (type(value) is not int or not 0 <= value <= 10**15):
            raise ValueError(f"{field} must be a non-negative integer or null")
        result[field] = value
    for field in MONEY_FIELDS:
        value = data.get(field)
        if value is None:
            result[field] = None
            continue
        if not isinstance(value, dict) or set(value) != {"amount", "currency"}:
            raise ValueError(f"{field} must have amount and currency")
        amount, currency = value["amount"], value["currency"]
        if (
            not isinstance(amount, str)
            or not isinstance(currency, str)
            or not CURRENCY.fullmatch(currency)
        ):
            raise ValueError(f"{field} requires a decimal string and three-letter currency code")
        try:
            number = Decimal(amount)
        except InvalidOperation as exc:
            raise ValueError(f"{field} amount is invalid") from exc
        minimum = -MAX_MONEY if field == "cohort_net_revenue" else Decimal(0)
        if (
            not number.is_finite()
            or not minimum <= number <= MAX_MONEY
            or number.as_tuple().exponent < -12
        ):
            raise ValueError(f"{field} amount is outside supported bounds")
        result[field] = {"amount": number, "currency": currency}
    period = data.get("period_type")
    if period is not None and period not in ("day", "other"):
        raise ValueError("period_type must be day, other or null")
    result["period_type"] = period
    complete = data.get("cohort_lifetime_complete")
    if complete is not None and type(complete) is not bool:
        raise ValueError("cohort_lifetime_complete must be boolean or null")
    result["cohort_lifetime_complete"] = complete
    return result


def metric(numerator, denominator, multiplier=1, currency=None):
    if numerator is None or denominator is None:
        return {"value": None, "reason": "missing_data", "currency": currency}
    if denominator == 0:
        return {"value": None, "reason": "zero_denominator", "currency": currency}
    with localcontext() as context:
        context.prec = 60
        value = (Decimal(numerator) * multiplier / Decimal(denominator)).quantize(
            Decimal("0.000001"), rounding=ROUND_HALF_UP
        )
    return {"value": str(value), "reason": None, "currency": currency}


def calculate(data: object) -> dict:
    values = parse_input(data)

    def monetary(money_field, count_field, multiplier=1):
        money = values[money_field]
        return metric(
            money["amount"] if money else None,
            values[count_field],
            multiplier,
            money["currency"] if money else None,
        )

    result = {
        "ecpm": monetary("ad_revenue", "impressions", 1000),
        "match_rate_percent": metric(values["matched_requests"], values["requests"], 100),
        "show_rate_percent": metric(values["impressions"], values["matched_requests"], 100),
        "page_rpm": monetary("ad_revenue", "pageviews", 1000),
        "ad_arpdau": monetary("ad_revenue", "active_users")
        if values["period_type"] == "day"
        else {"value": None, "reason": "requires_daily_period", "currency": None},
        "viewability_percent": metric(
            values["viewable_impressions"], values["measurable_impressions"], 100
        ),
        "affiliate_epc": monetary("affiliate_revenue", "affiliate_clicks"),
        "affiliate_conversion_percent": metric(
            values["affiliate_conversions"], values["affiliate_clicks"], 100
        ),
        "observed_cohort_revenue_per_user": monetary("cohort_revenue", "cohort_users")
        if values["cohort_observed_days"] not in (None, 0)
        else {"value": None, "reason": "requires_observed_cohort_window", "currency": None},
        "realized_ltv": monetary("cohort_net_revenue", "cohort_users")
        if values["cohort_lifetime_complete"] is True
        and values["cohort_observed_days"] not in (None, 0)
        else {"value": None, "reason": "requires_complete_observed_lifetime", "currency": None},
    }
    warnings = []
    for numerator, denominator in (
        ("matched_requests", "requests"),
        ("viewable_impressions", "measurable_impressions"),
    ):
        a, b = values[numerator], values[denominator]
        if a is not None and b is not None and a > b:
            warnings.append(
                f"{numerator} exceeds {denominator}; check scope and source definitions"
            )
    return {
        "schema_version": 1,
        "metrics": result,
        "warnings": warnings,
        "cohort_observed_days": values["cohort_observed_days"],
        "forecast": "NOT_CALCULATED",
        "currency_conversion": "NOT_CALCULATED",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "input", type=Path, help="Path to a local JSON input; do not use live data in fixtures"
    )
    args = parser.parse_args()
    try:
        data = json.loads(
            args.input.read_text(encoding="utf-8"), object_pairs_hook=unique_object
        )
        result = calculate(data)
    except (OSError, UnicodeError, ValueError, ArithmeticError) as exc:
        print(json.dumps({"error": type(exc).__name__}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0




def normalize_period(value):
    """Return a UTC date or timestamp for reconciliation of report revisions."""
    from datetime import date, datetime

    if not isinstance(value, str):
        raise ValueError("period must be an ISO date or aware timestamp")
    try:
        if len(value) == 10:
            return date.fromisoformat(value).isoformat()
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            raise ValueError("timestamp needs a timezone")
        return parsed.astimezone(UTC).isoformat()
    except ValueError as exc:
        raise ValueError("invalid report period") from exc


if __name__ == "__main__":
    raise SystemExit(main())
