"""Text for message boxes, shown as written.

A `QMessageBox` takes text that looks like HTML as HTML, and messages carry
file names, names from the game data and the words of errors.
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import Qt as GuiQt
from PySide6.QtWidgets import QMessageBox


def plain(text) -> str:
    """`text` as it must be handed to a message box to appear literally.

    Unchanged unless Qt would read it as rich text; then converted into rich
    text that shows exactly these characters.
    """
    text = str(text)
    if not GuiQt.mightBeRichText(text):
        return text
    return GuiQt.convertFromPlainText(text, Qt.WhiteSpaceNormal)


def ask(parent, title: str, details: str, question: str,
        default=QMessageBox.Yes) -> bool:
    """One Yes/No question, True for Yes. `title` is a few words; `details`
    say what changes and `question` ends the text, so the last line read is
    the one the buttons answer."""
    text = f"{details}\n\n{question}" if details else str(question)
    return QMessageBox.question(
        parent, title, plain(text), QMessageBox.Yes | QMessageBox.No,
        default) == QMessageBox.Yes
