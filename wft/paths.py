"""Folders the tracker makes, and paths as they are shown to other people."""
from __future__ import annotations

import os
import re
from pathlib import Path


def tilde(value) -> str:
    """`value` as text with the home folder written as `~`.

    For everything a person is asked to pass on (`wf doctor`, the log files):
    the home path carries the login name. Works on a single path and on a
    sentence or traceback that holds some. The login name in the mount point of
    a removable drive (`/run/media/<name>`) is replaced as well.
    """
    text = str(value)
    home = os.path.expanduser("~")
    homes = {home, os.path.realpath(home)}
    for folder in sorted((h.rstrip("/") for h in homes), key=len, reverse=True):
        if folder:
            text = re.sub(re.escape(folder) + r"(?![\w.\-])", "~", text)
    login = os.path.basename(home.rstrip("/"))
    if login:
        text = re.sub(r"(/run/media/)" + re.escape(login) + r"(?![\w.\-])",
                      r"\1...", text)
    return text


def write_whole(path, text: str) -> None:
    """Write `text` to `path` as UTF-8 through a file beside it, so that a
    reader finds the old content or the new one, never half of it."""
    target = Path(path)
    part = target.with_name(target.name + ".part")
    part.write_text(text, encoding="utf-8")
    os.replace(part, target)


def private_dir(path: Path) -> Path:
    """Create the folder, for its owner only when it is new (mode 0700).

    A folder that exists keeps the mode it has. Missing parents are made as
    usual: they are not the tracker's.
    """
    path = Path(path)
    if not path.is_dir():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.mkdir(mode=0o700, exist_ok=True)
    return path
