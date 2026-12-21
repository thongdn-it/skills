"""Read bounded regular source files without blocking on special files."""

import os
import stat
from pathlib import Path


class SourceSkipped(ValueError):
    """A source file cannot be read within the scanner's limits."""


def read_source(path: Path, limit: int) -> str:
    if not stat.S_ISREG(path.lstat().st_mode):
        raise SourceSkipped("non-regular")
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0)
    flags |= getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as source:
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise SourceSkipped("non-regular")
        if info.st_size > limit:
            raise SourceSkipped("oversized")
        content = source.read(limit + 1)
    if len(content) > limit:
        raise SourceSkipped("oversized")
    return content.decode("utf-8")
