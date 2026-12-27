"""Reconcile explicitly scoped network reports without mixing payment states."""
import argparse
import json
from collections import defaultdict
from decimal import Decimal

from analysis_inputs import currency_code, number, read_json, required_text
from revenue_metrics import normalize_period


def reconcile(rows):
    if not isinstance(rows, list):
        raise ValueError("expected a list of report rows")
    latest = {}
    ignored = 0
    for row in rows:
        if not isinstance(row, dict) or not set(("network", "platform", "market", "period",
                                                   "currency", "state", "source", "revision",
                                                   "amount")).issubset(row):
            raise ValueError("missing report fields")
        fields = ("network", "platform", "market", "period", "currency", "state", "source")
        key = tuple(required_text(row[field]) for field in fields)
        currency_code(key[4])
        key = (*key[:3], normalize_period(key[3]), *key[4:])
        if row["source"] != "network_report":
            ignored += 1
            continue  # SDK paid events are diagnostic, not additive.
        if row["state"] not in ("estimated", "finalized", "paid"):
            raise ValueError("unknown revenue state")
        revision = row["revision"]
        if type(revision) is not int or revision < 0:
            raise ValueError("invalid revision")
        amount = number(row["amount"])
        if amount < 0:
            raise ValueError("invalid amount")
        old = latest.get(key)
        if old and old[0] == revision and old[1] != amount:
            raise ValueError("conflicting revision")
        if not old or revision > old[0]:
            latest[key] = (revision, amount)
    totals = defaultdict(Decimal)
    for key, (_, amount) in latest.items():
        totals[(key[4], key[5])] += amount
    return {"totals": [{"currency": currency, "state": state, "amount": str(amount)}
                       for (currency, state), amount in sorted(totals.items())],
            "ignored_diagnostic_rows": ignored,
            "note": "Only disjoint report scopes may be summed; deduplicate users separately."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as stream:
        print(json.dumps(reconcile(read_json(stream)), indent=2))
