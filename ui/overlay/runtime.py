"""Where the overlay's socket and lock file live: a folder of this user alone.

Not the shared temporary folder: there the names can be guessed, and another
account of the machine could create them first.
"""
from __future__ import annotations

import os
import stat
import tempfile

from wft.i18n import msg


def _private(path: str) -> bool:
    """A real folder, ours, closed to everybody else."""
    try:
        info = os.lstat(path)
    except OSError:
        return False
    return (stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
            and not info.st_mode & 0o077)


def runtime_dir() -> str:
    """`$XDG_RUNTIME_DIR`; without a usable one a folder of mode 0700 in the
    temporary folder. `OSError` when that one is not ours."""
    path = os.environ.get("XDG_RUNTIME_DIR", "")
    if path and os.path.isabs(path) and _private(path):
        return path
    path = os.path.join(tempfile.gettempdir(), f"warframe-tracker-{os.getuid()}")
    try:
        os.mkdir(path, 0o700)
    except FileExistsError:
        pass
    if not _private(path):
        raise OSError(msg("{path} is not a folder of your own that only you can "
                          "open", path=path))
    return path
