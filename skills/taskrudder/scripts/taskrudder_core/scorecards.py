"""Compare like cohorts and surface data quality gaps."""

from collections import defaultdict


def scorecards(
    rows: list[dict], dimensions=("type", "complexity", "team", "environment"), min_sample: int = 5
) -> list[dict]:
    if min_sample < 1:
        raise ValueError("positive minimum sample required")
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row.get(k) for k in dimensions)].append(row)
    result = []
    for key, group in sorted(groups.items(), key=lambda pair: str(pair[0])):
        missing = {
            k: sum(row.get(k) is None or row.get(k) == "" or row.get(k) == [] for row in group)
            for k in (*dimensions, "evidence", "acceptance")
        }
        findings = [
            {"field": k, "missing": n, "action": "collect verified " + k}
            for k, n in missing.items()
            if n
        ]
        evidence = set()
        for row in group:
            refs = row.get("evidence")
            if isinstance(refs, str):
                evidence.add(refs)
            elif isinstance(refs, list):
                evidence.update(ref for ref in refs if isinstance(ref, str))
        result.append(
            {
                "cohort": dict(zip(dimensions, key, strict=True)),
                "n": len(group),
                "low_sample": len(group) < min_sample,
                "missing": missing,
                "coverage": {
                    k: {"known": len(group) - n, "denominator": len(group)}
                    for k, n in missing.items()
                },
                "evidence": sorted(evidence),
                "findings": findings,
            }
        )
    return result
