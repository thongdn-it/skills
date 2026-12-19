"""Service level DORA metrics from verified production evidence."""

from statistics import median

from taskrudder_core.cohorts import instant
from taskrudder_core.quality_metrics import ratio


def dora_metrics(deployments: list[dict], service: str, start, end) -> dict:
    if start >= end:
        raise ValueError("positive period required")
    rows = [
        d
        for d in deployments
        if d["service"] == service
        and d.get("environment") == "production"
        and d.get("verification") == "verified"
        and d.get("evidence")
        and start <= instant(d["deployed_at"]) < end
    ]
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("duplicate deployment IDs")
    lead, recovery = [], []
    failed, rework = [], []
    for d in rows:
        if d.get("committed_at"):
            h = (instant(d["deployed_at"]) - instant(d["committed_at"])).total_seconds() / 3600
            if h < 0:
                raise ValueError("negative change lead time")
            lead.append(h)
        if d.get("failed") is not None:
            failed.append(bool(d["failed"]))
        if d.get("incident_rework") is not None:
            rework.append(bool(d["incident_rework"]))
        if d.get("failed") and d.get("restored_at") and d.get("failure_at"):
            h = (instant(d["restored_at"]) - instant(d["failure_at"])).total_seconds() / 3600
            if h < 0:
                raise ValueError("negative recovery time")
            recovery.append(h)
    return {
        "service": service,
        "deployments": len(rows),
        "change_lead_hours": median(lead) if lead else None,
        "deployment_frequency_per_day": len(rows) / ((end - start).total_seconds() / 86400)
        if rows
        else None,
        "failed_recovery_hours": median(recovery) if recovery else None,
        "change_fail_rate": ratio(sum(failed), len(failed)),
        "deployment_rework_rate": ratio(sum(rework), len(rework)),
        "coverage": {
            "lead": len(lead),
            "recovery": len(recovery),
            "failure": len(failed),
            "rework": len(rework),
        },
    }
