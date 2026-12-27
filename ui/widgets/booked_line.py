"""The line a page shows after a button booked something.

A booking changes the list it was pressed in: the row goes and the next one
moves under the pointer. The line says what was booked and stays until the
next booking replaces it, with "Undo" where the page can take it back.
"""
from __future__ import annotations

from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QWidget

from ui import theme
from wft.i18n import t


class BookedLine(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._undo = None
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(theme.px(0.8))
        self.label = QLabel()
        self.label.setWordWrap(True)
        self.label.setStyleSheet(theme.text("body", theme.GOOD, 600))
        self.button = QPushButton(t("Undo"))
        self.button.setToolTip(t("Takes this one booking back"))
        self.button.clicked.connect(self._take_back)
        row.addWidget(self.label, 1)
        row.addWidget(self.button)
        self.hide()

    def say(self, text: str, undo=None) -> None:
        """Show `text`; `undo` is what the button calls, None for no button."""
        self._undo = undo
        self.label.setText(text)
        self.button.setVisible(undo is not None)
        self.show()

    def _take_back(self) -> None:
        undo, self._undo = self._undo, None
        if undo is not None:
            undo()
