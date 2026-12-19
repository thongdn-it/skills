"""GitHub Projects adapter over explicit host capabilities."""

from taskrudder_core.contracts import Record, Result
from taskrudder_core.jira_write import normalize_write_error
from taskrudder_core.tracker import Host


class GitHubProjects:
    def __init__(self, host: Host):
        self.host = host

    def find(self, key: str) -> Result:
        missing = self.host.capabilities.require("github.project.find")
        if missing:
            return missing
        response = self.host.call("github.project.find", key=key)
        if not response.get("complete"):
            return Result("partial", errors=("project lookup incomplete",))
        rows = response.get("records", [])
        if any(row.get("key") != key for row in rows):
            return Result("unknown", errors=("canonical key mismatch",))
        records = tuple(
            Record(r["key"], r["locator"], str(r.get("version", "")), r["data"]) for r in rows
        )
        return Result("verified", records, True, sources=tuple(response.get("sources", ())))

    def _check(self, operation: str, data: dict) -> None:
        if operation not in self.host.capabilities.operations:
            raise PermissionError("host cannot guarantee guarded project writes")
        if set(data) - self.host.capabilities.writable_fields:
            raise PermissionError("project field not writable")

    def create(self, key: str, data: dict) -> None:
        operation = "github.project.create_unique"
        self._check(operation, data)
        response = self.host.call(operation, key=key, data=data)
        if isinstance(response, dict):
            normalize_write_error(response)

    def update(self, locator: str, data: dict, expected_version: str) -> None:
        operation = "github.project.update_versioned"
        self._check(operation, data)
        if not expected_version:
            raise PermissionError("version required")
        response = self.host.call(
            operation, locator=locator, data=data, expected_version=expected_version
        )
        if isinstance(response, dict):
            normalize_write_error(response)
