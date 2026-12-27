"""Scenario estimates using explicit opportunities, fill, display rate and eCPM."""
import argparse
import json

from analysis_inputs import currency_code, number, read_json, required_text


def forecast(scenarios):
    required = {"conservative", "base", "optimistic"}
    if set(scenarios) != required:
        raise ValueError("provide conservative, base and optimistic scenarios")
    result = {}
    currency = None
    for name, inputs in scenarios.items():
        if not isinstance(inputs, dict):
            raise ValueError("invalid scenario")
        fields = ("daily_opportunities", "fill_rate", "display_rate", "ecpm")
        if not set((*fields, "currency", "source", "confidence")).issubset(inputs):
            raise ValueError("missing forecast assumptions")
        opportunities, fill, display, ecpm = (number(inputs[k]) for k in fields)
        code = currency_code(inputs["currency"])
        if len(code) != 3 or not code.isupper() or (currency and code != currency):
            raise ValueError("inconsistent currency")
        currency = code
        source = required_text(inputs["source"])
        confidence = required_text(inputs["confidence"])
        if confidence not in ("low", "medium", "high"):
            raise ValueError("invalid confidence")
        if (not all(x.is_finite() for x in (opportunities, fill, display, ecpm))
                or opportunities < 0 or ecpm < 0 or not 0 <= fill <= 1
                or not 0 <= display <= 1):
            raise ValueError("invalid forecast assumptions")
        daily = opportunities * fill * display * ecpm / 1000
        assumptions = dict(zip(fields, map(str, (opportunities, fill, display, ecpm)), strict=True))
        result[name] = {"currency": currency, "source": source, "confidence": confidence,
                        "assumptions": assumptions,
                        "daily": str(daily),
                        "monthly_30_days": str(daily * 30),
                        "annual_365_days": str(daily * 365)}
    return result


def compare_options(options):
    """Keep market, platform, network and format estimates separate."""
    if not isinstance(options, list) or not options:
        raise ValueError("provide options")
    result = []
    for option in options:
        fields = ("option", "market", "platform", "network", "format")
        if not isinstance(option, dict) or not set((*fields, "scenarios")).issubset(option):
            raise ValueError("missing option dimensions")
        result.append({**{k: required_text(option[k]) for k in fields},
                       "forecast": forecast(option["scenarios"])})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as stream:
        data = read_json(stream)
        print(json.dumps(compare_options(data) if isinstance(data, list) else forecast(data),
                         indent=2))
