"""Strict input helpers for advertising analysis tools."""
import json
import math
from decimal import Decimal, InvalidOperation


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def read_json(stream):
    def reject_constant(value):
        raise ValueError(f"invalid number: {value}")
    return json.load(stream, object_pairs_hook=unique_object, parse_constant=reject_constant)


def number(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError("expected a finite number")
    try:
        parsed = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("invalid number") from exc
    if not parsed.is_finite() or not math.isfinite(float(parsed)):
        raise ValueError("expected a finite number")
    return parsed


def required_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected nonempty text")
    return value


def currency_code(value):
    value = required_text(value)
    if len(value) != 3 or not value.isascii() or not value.isalpha() or not value.isupper():
        raise ValueError("invalid currency code")
    return value
