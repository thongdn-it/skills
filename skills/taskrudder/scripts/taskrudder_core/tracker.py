"""Host supplied tracker capabilities and paginated read contracts."""

from collections.abc import Callable
from dataclasses import dataclass

from taskrudder_core.contracts import Result


@dataclass(frozen=True)
class Capabilities:
    operations: frozenset[str]
    writable_fields: frozenset[str] = frozenset()

    def require(self, operation: str) -> Result | None:
        if operation not in self.operations:
            return Result("unsupported", errors=("host capability unavailable: " + operation,))
        return None


class Host:
    """The host provides normalized responses and enforces its own permissions."""

    def __init__(self, capabilities: Capabilities, invoke: Callable):
        self.capabilities = capabilities
        self.invoke = invoke

    def call(self, operation: str, **arguments):
        if operation not in self.capabilities.operations:
            raise NotImplementedError(operation)
        return self.invoke(operation, arguments)
