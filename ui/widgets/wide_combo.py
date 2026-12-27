"""A list box as wide as its longest entry, where the window has the room.

The language lists in Settings carry a note behind a language ("translated by
machine, not proofread"), which no box of the page's one field width holds. This
box asks for the width of its longest entry, gives way down to the page's field
width in a narrow window, and opens its list wide enough for every entry.
"""
from __future__ import annotations

from PySide6.QtWidgets import QComboBox, QSizePolicy

from ui import theme


class WideComboBox(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

    def minimumSizeHint(self):
        hint = super().minimumSizeHint()
        hint.setWidth(min(hint.width(), theme.px(12)))
        return hint

    def showPopup(self):
        view = self.view()
        room = view.verticalScrollBar().sizeHint().width() + 2 * view.frameWidth()
        view.setMinimumWidth(view.sizeHintForColumn(0) + room)
        super().showPopup()
