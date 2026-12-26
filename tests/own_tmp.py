"""One temporary folder per test script, removed when the script ends.

The test scripts make many temporary folders (configuration, a copy of the
game data, a home for the installer) and did not remove all of them: on a
machine whose temporary folder is kept in memory, two days of test runs had
left 2,400 folders and 2.8 GB there. Imported once, before any test makes a
folder: every `tempfile` call of this process, and of the programs it starts
(they read `TMPDIR`), then lands in one folder of its own, and that folder is
removed at exit, whatever the checks left behind.

`tests/pin_language.py` imports this, so every test script has it.
"""
from __future__ import annotations

import atexit
import os
import shutil
import tempfile

#: The folder of this test script; everything temporary is below it.
FOLDER = tempfile.mkdtemp(prefix="wft-test-")

tempfile.tempdir = FOLDER
os.environ["TMPDIR"] = FOLDER


def remove(folder: str = FOLDER, owner: int = os.getpid()) -> None:
    """Remove the folder now. For a script that ends through `os._exit`, which
    runs no exit handler: started on its own (not by `run_all.py`, whose folder
    holds those of the scripts it starts) it left its folder behind."""
    # A forked child that ends through `sys.exit` runs this too and must not
    # take the folder from under its parent.
    if os.getpid() == owner:
        shutil.rmtree(folder, ignore_errors=True)


atexit.register(remove)
