"""Is this the portable download, the one that brings its own Python and OCR?

The portable archive is the normal release plus a folder `runtime/` beside
`install.sh` (built by `packaging/portable/build.py`). Everything that has to
know asks here; `install.sh` asks the same question in shell. Imports only the
standard library.
"""
from __future__ import annotations

from pathlib import Path

from wft.i18n import N_, msg

ROOT = Path(__file__).resolve().parent.parent

#: The bundled Python, packages and tesseract.
RUNTIME = ROOT / "runtime"


def active() -> bool:
    return (RUNTIME / "python").is_dir()


def package_hint(package: str) -> str:
    """Where a missing part of the program comes from, for a message in brackets."""
    if active():
        return N_("part of this download: unpack the archive again")
    return msg("package {package}", package=package)


def system_hint(package: str) -> str:
    """The same for a tool of the desktop, which no download brings along."""
    if active():
        return msg("'{package}' of your system, not part of this download",
                   package=package)
    return msg("package {package}", package=package)
