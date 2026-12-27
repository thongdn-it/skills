"""Compare matching audit periods against owner-approved UX thresholds."""
import argparse
import json

from analysis_inputs import currency_code, number, read_json, required_text


def compare(previous, current, thresholds):
    for audit in (previous, current):
        if not isinstance(audit, dict):
            raise ValueError("invalid audit")
        required_text(audit.get("scope"))
        currency_code(audit.get("currency"))
        if type(audit.get("period_days")) is not int or audit["period_days"] <= 0:
            raise ValueError("invalid period_days")
    for field in ("scope", "currency", "period_days"):
        if previous[field] != current[field]:
            raise ValueError(f"incomparable {field}")
    samples = [previous.get("sample_size"), current.get("sample_size")]
    uncertainty = ("Sample size missing or small; interpret changes cautiously"
                   if any(type(n) is not int or n < 100 for n in samples)
                   else "Check experiment design and statistical uncertainty")
    error = None
    if previous.get("forecast") is not None and current.get("actual") is not None:
        error = str(number(current["actual"]) - number(previous["forecast"]))
    alerts = []
    for metric, rule in thresholds.items():
        before, after = previous["metrics"].get(metric), current["metrics"].get(metric)
        if before is None or after is None:
            alerts.append({"metric": metric, "status": "unknown"})
            continue
        before, after = number(before), number(after)
        limit = number(rule["max_change"])
        direction = rule["direction"]
        if direction not in ("increase", "decrease") or limit < 0:
            raise ValueError("invalid threshold")
        adverse = after - before if direction == "increase" else before - after
        if adverse > limit:
            alerts.append({"metric": metric, "status": "breach", "change": str(after - before)})
    return {"alerts": alerts, "uncertainty": uncertainty, "forecast_error": error,
            "experiment_hypothesis": current.get("hypothesis"),
            "incomplete": any(a["status"] == "unknown" for a in alerts),
            "recommendation": (
        "Investigate and propose adjustment or rollback" if any(
            a["status"] == "breach" for a in alerts) else "Collect missing metrics" if any(
            a["status"] == "unknown" for a in alerts) else "Review available evidence")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as stream:
        data = read_json(stream)
    print(json.dumps(compare(data["previous"], data["current"], data["thresholds"]), indent=2))
