"""Work item specifications with explicit unknowns for drafts."""

REQUIRED = frozenset(
    {
        "title",
        "goal",
        "scope",
        "non_scope",
        "acceptance_criteria",
        "definition_of_done",
        "assignee_id",
        "priority",
        "dependencies",
        "commitment",
    }
)


def check_spec(item: dict) -> list[str]:
    errors = [f"missing field {key}" for key in sorted(REQUIRED - item.keys())]
    if errors:
        return errors
    if item["commitment"] not in ("not-committed", "committed"):
        errors.append("invalid commitment")
    for field in ("acceptance_criteria", "definition_of_done", "dependencies"):
        if not isinstance(item[field], list):
            errors.append(f"{field} must be a list")
    if item.get("status") not in (None, "draft", "backlog"):
        for field in (
            "goal",
            "scope",
            "acceptance_criteria",
            "definition_of_done",
            "assignee_id",
            "priority",
        ):
            if not item[field]:
                errors.append(f"{field} is required for ready work")
    if item["commitment"] == "committed" and not all(
        item.get(key) for key in ("assignee_id", "due_date", "due_approval_id")
    ):
        errors.append("commitment requires owner and approved due date")
    return errors


def draft_template(title: str) -> dict:
    return {
        "title": title,
        "goal": None,
        "scope": None,
        "non_scope": None,
        "acceptance_criteria": [],
        "definition_of_done": [],
        "assignee_id": None,
        "priority": None,
        "dependencies": [],
        "commitment": "not-committed",
        "status": "draft",
    }
