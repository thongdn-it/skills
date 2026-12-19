"""Inspect dependency direction and unresolved risk without inventing priorities."""


def dependency_audit(graph: dict[str, list[str]]) -> dict:
    missing = sorted({dep for deps in graph.values() for dep in deps if dep not in graph})
    visited, active, cycles = set(), [], []

    def visit(node):
        if node in active:
            cycles.append(active[active.index(node) :] + [node])
            return
        if node in visited or node not in graph:
            return
        active.append(node)
        for dep in sorted(graph[node]):
            visit(dep)
        active.pop()
        visited.add(node)

    for node in sorted(graph):
        visit(node)
    return {"missing": missing, "cycles": cycles}


def blocker(item: str, dependency: str, owner: str | None, next_action: str) -> dict:
    if not item or not dependency or not next_action:
        raise ValueError("item, dependency and next action required")
    return {
        "blocked_item": item,
        "blocked_by": dependency,
        "owner": owner,
        "next_action": next_action,
    }


def risk_entry(
    description: str, severity: str | None, priority: str | None, decision: str | None = None
) -> dict:
    if not description:
        raise ValueError("risk description required")
    return {
        "description": description,
        "severity": severity,
        "priority": priority,
        "decision": decision,
    }
