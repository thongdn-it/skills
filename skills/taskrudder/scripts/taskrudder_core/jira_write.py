"""Bounded Jira writes through host capabilities."""

from datetime import date, datetime

from taskrudder_core.authorization import Grant, Mode, authorize
from taskrudder_core.contracts import ConflictError, PartialWriteError, Result, UnsupportedError
from taskrudder_core.jira import JiraReader
from taskrudder_core.lifecycle import TRANSITIONS


class JiraWriter:
    """Host operations must enforce unique canonical keys and version preconditions."""

    def __init__(self, reader: JiraReader):
        self.reader = reader
        self.host = reader.host

    def find(self, key: str) -> Result:
        if self.host.capabilities.require("jira.find"):
            return Result("unsupported", errors=("canonical lookup unavailable",))
        result = self.host.call("jira.find", key=key, fields=list(self.reader.fields.values()))
        if not result.get("complete"):
            return Result("partial", complete=False, errors=("canonical search incomplete",))
        rows = tuple(self.reader.map_issue(i) for i in result["issues"])
        if any(row.key != key for row in rows):
            return Result("unknown", errors=("canonical key mismatch",))
        return Result("verified", rows, True)

    def _human_actor(self, actor_id: str) -> str:
        if not actor_id or not {"jira.resolve_actor", "jira.resolve_account"} <= (
            self.host.capabilities.operations
        ):
            raise PermissionError("verified human assignee required")
        actor = self.host.call("jira.resolve_actor", actor_id=actor_id)
        if not (
            actor.get("verified") is True
            and actor.get("actor_type") == "human"
            and actor.get("actor_id") == actor_id
            and actor.get("account_id")
        ):
            raise PermissionError("verified human assignee required")
        return actor["account_id"]

    def plan_dates(self, changes: dict, evidence: str, due_approval: str | None = None) -> dict:
        """Prepare editable date fields and an audit fallback for unavailable fields."""
        if not changes or set(changes) - {"actual_start", "actual_end", "due_date"} or not evidence:
            raise ValueError("supported date fields and evidence required")
        if "due_date" in changes and not due_approval:
            raise ValueError("due date requires approval")
        writable, fallback = {}, {}
        for name, value in changes.items():
            if not isinstance(value, str) or not value:
                raise ValueError("date value required")
            try:
                parsed = datetime.fromisoformat(value) if "T" in value else None
                if parsed is not None and parsed.utcoffset() is None:
                    raise ValueError("timestamp requires offset")
                if parsed is None:
                    if name != "due_date":
                        raise ValueError("actual timestamps require offset")
                    date.fromisoformat(value)
            except ValueError as exc:
                raise ValueError("invalid date value for " + name) from exc
            field = self.reader.fields.get(name)
            if field and field.lower() in {"resolutiondate", "created", "updated", "status"}:
                field = None
            if field and field in self.host.capabilities.writable_fields:
                writable[name] = value
            else:
                fallback[name] = value
        return {
            "fields": writable,
            "audit_fallback": {
                "dates": fallback,
                "evidence": evidence,
                "due_approval": due_approval,
            }
            if fallback
            else None,
        }

    def _fields(self, data: dict) -> dict:
        if "status" in data:
            raise PermissionError("status changes require an authorized transition")
        if set(data) - self.reader.fields.keys():
            raise PermissionError("unknown canonical field")
        data = data.copy()
        if data.get("assignee") is not None:
            data["assignee"] = {"accountId": self._human_actor(data["assignee"])}
        mapped = {self.reader.fields[k]: v for k, v in data.items()}
        if any(k.lower() in {"status", "resolutiondate", "created", "updated"} for k in mapped):
            raise PermissionError("system fields require the appropriate lifecycle operation")
        if any(k.lower() == "assignee" for k in mapped) and "assignee" not in data:
            raise PermissionError("assignee requires human identity verification")
        if set(mapped) - self.host.capabilities.writable_fields:
            raise PermissionError("field not writable")
        return mapped

    def create(self, key: str, data: dict) -> None:
        if "jira.create_unique" not in self.host.capabilities.operations:
            raise UnsupportedError("unique creation unavailable")
        response = self.host.call("jira.create_unique", key=key, fields=self._fields(data))
        if isinstance(response, dict):
            normalize_write_error(response)

    def update(self, locator: str, data: dict, expected_version: str) -> None:
        if "jira.update_versioned" not in self.host.capabilities.operations:
            raise UnsupportedError("versioned update unavailable")
        if not expected_version:
            raise ConflictError("version required")
        response = self.host.call(
            "jira.update_versioned",
            key=locator,
            fields=self._fields(data),
            expected_version=expected_version,
        )
        if isinstance(response, dict):
            normalize_write_error(response)

    def operation(
        self,
        name: str,
        key: str,
        payload: dict,
        operation_id: str,
        now: datetime,
        grant: Grant | None,
    ) -> dict:
        fields = {
            "transition": {"status_name"},
            "link": {"target", "type"},
            "comment": {"body"},
            "assign": {"actor_id"},
            "sprint_membership": {"sprint_id"},
        }
        expected_fields = fields.get(name, set())
        if (
            name == "transition"
            and self.reader.states.get(payload.get("status_name")) == "in_progress"
        ):
            expected_fields = {"status_name", "evidence"}
        if name not in fields or set(payload) != expected_fields or not operation_id:
            raise PermissionError("unsupported operation")
        if (
            name == "transition"
            and expected_fields == {"status_name", "evidence"}
            and not payload["evidence"]
        ):
            raise PermissionError("actual start or reopen evidence required")
        if name == "transition" and self.reader.states.get(payload["status_name"]) not in {
            "backlog",
            "ready",
            "in_progress",
            "review",
            "cancelled",
        }:
            raise PermissionError("unmapped or acceptance transition")
        action = {"link": "link", "comment": "comment"}.get(name, "update")
        decision = authorize(Mode.BOUNDED_WRITE, action, key, now, grant)
        if not decision.allowed:
            raise PermissionError(decision.reason)
        target_field = {
            "link": "target",
            "assign": "actor_id",
            "sprint_membership": "sprint_id",
        }.get(name)
        if target_field and (grant is None or payload[target_field] not in grant.targets):
            raise PermissionError("operation target outside grant scope")
        if not {"jira." + name, "jira.find_operation", "jira.verify_operation"} <= (
            self.host.capabilities.operations
        ):
            return {"outcome": "unsupported"}
        if name == "assign":
            payload = {"actor_id": self._human_actor(payload["actor_id"])}
        try:
            prior = self.host.call(
                "jira.find_operation",
                key=key,
                operation_id=operation_id,
                name=name,
                payload=payload,
            )
        except (TimeoutError, PermissionError, OSError):
            return {"outcome": "unknown"}
        if not prior.get("complete"):
            return {"outcome": "partial"}
        if prior.get("exists"):
            return {"outcome": "verified" if prior.get("matches") else "conflict"}
        if name == "transition":
            current = self.reader.get_item(key)
            if not current.complete or len(current.records) != 1:
                return {"outcome": "unknown"}
            status = current.records[0].data.get("status")
            target = self.reader.states[payload["status_name"]]
            if target not in TRANSITIONS.get(status, set()):
                return {"outcome": "conflict"}
            if status == "backlog" and target == "ready":
                from taskrudder_core.specification import check_spec

                item = {**current.records[0].data, "status": "ready"}
                item["assignee_id"] = item.get("assignee")
                if check_spec(item):
                    return {"outcome": "failed", "reason": "ready criteria incomplete"}
        try:
            response = self.host.call(
                "jira." + name, key=key, payload=payload, operation_id=operation_id
            )
            if isinstance(response, dict):
                normalize_write_error(response)
        except ConflictError:
            return {"outcome": "conflict"}
        except PartialWriteError:
            return {"outcome": "partial"}
        except PermissionError:
            return {"outcome": "failed"}
        except (TimeoutError, OSError):
            pass
        try:
            verified = self.host.call(
                "jira.verify_operation",
                key=key,
                name=name,
                payload=payload,
                operation_id=operation_id,
            )
        except (TimeoutError, PermissionError, OSError):
            return {"outcome": "unknown"}
        return {"outcome": "verified" if verified.get("matches") else "unknown"}


def normalize_write_error(response: dict) -> None:
    if response.get("conflict"):
        raise ConflictError("concurrent change")
    if response.get("partial"):
        raise PartialWriteError("partial update")
    if response.get("denied"):
        raise PermissionError("permission denied")
