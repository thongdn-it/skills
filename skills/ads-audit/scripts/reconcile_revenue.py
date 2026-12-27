"""Reconcile explicitly scoped network reports without mixing payment states."""
import argparse
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation


def reconcile(rows):
    if not isinstance(rows, list):
        raise ValueError("expected a list of report rows")
    latest = {}
    for row in rows:
        key = tuple(row[field] for field in ("network", "platform", "market", "period",
                                             "currency", "state", "source"))
        if row["source"] != "network_report":
            continue  # SDK paid events are diagnostic, not additive.
        if row["state"] not in ("estimated", "finalized", "paid"):
            raise ValueError("unknown revenue state")
        revision = row["revision"]
        if type(revision) is not int or revision < 0:
            raise ValueError("invalid revision")
        try:
            amount = Decimal(row["amount"])
        except (InvalidOperation, TypeError) as exc:
            raise ValueError("invalid amount") from exc
        if not amount.is_finite() or amount < 0:
            raise ValueError("invalid amount")
        old = latest.get(key)
        if old and old[0] == revision and old[1] != amount:
            raise ValueError("conflicting revision")
        if not old or revision > old[0]:
            latest[key] = (revision, amount)
    totals = defaultdict(Decimal)
    for key, (_, amount) in latest.items():
        totals[(key[4], key[5])] += amount
    return [{"currency": currency, "state": state, "amount": str(amount)}
            for (currency, state), amount in sorted(totals.items())]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as stream:
        print(json.dumps(reconcile(json.load(stream)), indent=2))
