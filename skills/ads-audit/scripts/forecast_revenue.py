"""Scenario estimates using explicit opportunities, fill, display rate and eCPM."""
import argparse
import json
from decimal import Decimal


def forecast(scenarios):
    required = {"conservative", "base", "optimistic"}
    if set(scenarios) != required:
        raise ValueError("provide conservative, base and optimistic scenarios")
    result = {}
    for name, inputs in scenarios.items():
        opportunities = Decimal(str(inputs["daily_opportunities"]))
        fill = Decimal(str(inputs["fill_rate"]))
        display = Decimal(str(inputs["display_rate"]))
        ecpm = Decimal(str(inputs["ecpm"]))
        if (not all(x.is_finite() for x in (opportunities, fill, display, ecpm))
                or opportunities < 0 or ecpm < 0 or not 0 <= fill <= 1
                or not 0 <= display <= 1):
            raise ValueError("invalid forecast assumptions")
        daily = opportunities * fill * display * ecpm / 1000
        result[name] = {"currency": inputs["currency"], "daily": str(daily),
                        "monthly_30_days": str(daily * 30),
                        "annual_365_days": str(daily * 365)}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as stream:
        print(json.dumps(forecast(json.load(stream)), indent=2))
