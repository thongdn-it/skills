"""Compare matching audit periods against owner-approved UX thresholds."""
import argparse
import json


def compare(previous, current, thresholds):
    for field in ("scope", "currency", "period_days"):
        if previous[field] != current[field]:
            raise ValueError(f"incomparable {field}")
    alerts = []
    for metric, rule in thresholds.items():
        before, after = previous["metrics"].get(metric), current["metrics"].get(metric)
        if before is None or after is None:
            alerts.append({"metric": metric, "status": "unknown"})
            continue
        limit = rule["max_change"]
        direction = rule["direction"]
        if direction not in ("increase", "decrease") or limit < 0:
            raise ValueError("invalid threshold")
        adverse = after - before if direction == "increase" else before - after
        if adverse > limit:
            alerts.append({"metric": metric, "status": "breach", "change": after - before})
    return {"alerts": alerts, "recommendation": (
        "Investigate and propose adjustment or rollback" if any(
            a["status"] == "breach" for a in alerts) else "Review available evidence")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as stream:
        data = json.load(stream)
    print(json.dumps(compare(data["previous"], data["current"], data["thresholds"]), indent=2))
