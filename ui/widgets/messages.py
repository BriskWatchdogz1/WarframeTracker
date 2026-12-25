"""Text for message boxes, shown as written.

A `QMessageBox` takes text that looks like HTML as HTML, and messages carry
file names, names from the game data and the words of errors.
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import Qt as GuiQt


def plain(text) -> str:
    """`text` as it must be handed to a message box to appear literally.

    Unchanged unless Qt would read it as rich text; then converted into rich
    text that shows exactly these characters.
    """
    text = str(text)
    if not GuiQt.mightBeRichText(text):
        return text
    return GuiQt.convertFromPlainText(text, Qt.WhiteSpaceNormal)
