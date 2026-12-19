"""Workforce reporting safeguards."""

from copy import deepcopy


def workforce_report(rows: list[dict], individual: bool, authorized: bool) -> dict:
    if individual and not authorized:
        raise PermissionError("individual reporting requires explicit access")
    if individual:
        return {"individuals": deepcopy(rows)}
    return {"count": len(rows), "individuals": None}


def correct_evidence(original: dict, replacement: dict, reason: str, reviewer: str) -> dict:
    if not reason or not reviewer:
        raise ValueError("reason and reviewer required")
    return {
        "original": deepcopy(original),
        "correction": deepcopy(replacement),
        "reason": reason,
        "reviewer": reviewer,
    }


def personnel_decision(action: str) -> None:
    raise PermissionError("automated personnel decisions are outside scope")
