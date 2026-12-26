"""The names the interface uses to send somebody into the guide.

Each is the English name; the German catalogue has the German one, so that
`shown()` or a placeholder gives the file and the chapter of the interface's
language.
"""
from __future__ import annotations

from wft.i18n import N_

#: The illustrated guide in the release archive.
PDF = N_("GUIDE.pdf")
#: Its source, which only a git checkout has.
SOURCE = N_("docs/GUIDE.md")
#: The guide's chapter about updating, as its heading reads.
UPDATE_CHAPTER = N_("How to update")
