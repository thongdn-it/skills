"""Version-guarded local JSON records in an explicitly selected directory."""

import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path

from taskrudder_core.contracts import ConflictError, Record, Result


class LocalTracker:
    def __init__(self, directory: Path):
        self.root = directory.resolve(strict=True)
        if not self.root.is_dir():
            raise ValueError("tracker directory must exist")

    def _path(self, key: str) -> Path:
        if not key:
            raise ValueError("canonical key required")
        return self.root / (hashlib.sha256(key.encode()).hexdigest() + ".json")

    @contextmanager
    def _lock(self, path: Path):
        lock = path.with_suffix(".lock")
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as exc:
            raise ConflictError("record is locked") from exc
        try:
            os.close(fd)
            yield
        finally:
            lock.unlink()

    def _read(self, key: str) -> Record | None:
        path = self._path(key)
        if path.is_symlink():
            raise PermissionError("symlink forbidden")
        if not path.exists():
            return None
        raw = path.read_bytes()
        data = json.loads(raw)
        if (
            not isinstance(data, dict)
            or data.get("key") != key
            or not isinstance(data.get("data"), dict)
            or type(data.get("revision")) is not int
            or data["revision"] < 1
        ):
            raise ValueError("invalid local record")
        return Record(key, key, str(data["revision"]), data["data"])

    def find(self, key: str) -> Result:
        try:
            record = self._read(key)
        except (OSError, ValueError) as exc:
            return Result("unknown", errors=(type(exc).__name__,))
        return Result("verified", (record,) if record else (), True, sources=(str(self.root),))

    def _write(self, path: Path, key: str, data: dict, revision: int) -> None:
        raw = json.dumps(
            {"key": key, "data": data, "revision": revision}, sort_keys=True, allow_nan=False
        ).encode()
        with tempfile.NamedTemporaryFile(dir=self.root, delete=False) as stream:
            temp = Path(stream.name)
            try:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            except BaseException:
                temp.unlink(missing_ok=True)
                raise
        try:
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)

    def create(self, key: str, data: dict) -> None:
        path = self._path(key)
        with self._lock(path):
            if self._read(key) is not None:
                raise ConflictError("key exists")
            self._write(path, key, data, 1)

    def update(self, locator: str, data: dict, expected_version: str) -> None:
        path = self._path(locator)
        with self._lock(path):
            record = self._read(locator)
            if not record or not expected_version or record.version != expected_version:
                raise ConflictError("version changed")
            self._write(path, locator, {**record.data, **data}, int(record.version) + 1)
