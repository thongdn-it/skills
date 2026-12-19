"""Plan idempotent portfolio onboarding from a brief and a complete snapshot."""

from dataclasses import dataclass

from taskrudder_core.contracts import Plan, Record


@dataclass(frozen=True)
class Brief:
    key: str
    name: str
    aliases: tuple[str, ...]
    capabilities: tuple[str, ...]
    legacy_implementation: bool = False


def onboarding(brief: Brief, records: list[Record], complete: bool) -> list[Plan]:
    if not complete:
        raise ValueError("complete project and capability search required")
    if not brief.key or not brief.name or len(set(brief.capabilities)) != len(brief.capabilities):
        raise ValueError("stable project key, name and unique capabilities required")
    names = {s.casefold().strip() for s in (brief.key, *brief.aliases) if s.strip()}
    matches = [
        r
        for r in records
        if r.data.get("kind") == "project"
        and names.intersection({s.casefold().strip() for s in (r.key, *r.data.get("aliases", []))})
    ]
    if len(matches) > 1:
        raise ValueError("ambiguous project aliases")
    project_key = matches[0].key if matches else brief.key
    previous = matches[0].data if matches else {}
    data = {
        "kind": "project",
        "name": brief.name,
        "aliases": sorted(set(previous.get("aliases", [])) | set(brief.aliases)),
        "implementation": "legacy"
        if brief.legacy_implementation
        else previous.get("implementation", "planned"),
        "qa": previous.get("qa", "unverified"),
    }
    plans = []
    by_key = {r.key: r for r in records}
    if len(by_key) != len(records):
        raise ValueError("duplicate canonical keys in snapshot")

    def upsert(key, values):
        previous = by_key.get(key)
        if previous:
            plans.append(Plan("update", key, values, previous.version))
        else:
            plans.append(Plan("create", key, values))

    upsert(project_key, data)
    upsert(project_key + "/home", {"kind": "project_home", "project": project_key})
    for capability in sorted(brief.capabilities):
        key = project_key + "/capability/" + capability
        upsert(key, {"kind": "epic", "project": project_key, "capability": capability})
    return plans
