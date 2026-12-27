"""A row that stands in one line where there is room, else one part under the
other.

A plain QHBoxLayout keeps its whole width in a narrow window and holds the page
wider than it, so that what stands at the right goes out of sight. Where there
is room this is that row, stretch factors included.
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QBoxLayout, QSizePolicy, QWidget


class StackRow(QWidget):
    def __init__(self, spacing: int | None = None, parent=None):
        super().__init__(parent)
        #: No ground of its own, or it shows as a patch inside a card.
        self.setObjectName("StackRow")
        self.setStyleSheet("#StackRow { background: transparent; }")
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        self.box = QBoxLayout(QBoxLayout.LeftToRight, self)
        self.box.setContentsMargins(0, 0, 0, 0)
        if spacing is not None:
            self.box.setSpacing(spacing)
        #: (widget, stretch, the width it wants at least beside the others)
        self._parts: list = []

    def addWidget(self, widget: QWidget, stretch: int = 0,  # noqa: N802
                  least: int = 0) -> None:
        self._parts.append((widget, stretch, least))
        self.box.addWidget(widget, stretch)

    def addStretch(self, stretch: int = 1) -> None:  # noqa: N802
        self.box.addStretch(stretch)

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        # The width of the stacked form, or it could never get narrow enough to
        # stack.
        size = super().minimumSizeHint()
        size.setWidth(max((w.minimumSizeHint().width()
                           for w, _s, _l in self._parts if not w.isHidden()),
                          default=0))
        return size

    def _arrange(self) -> None:
        parts = [(w, least) for w, _s, least in self._parts if not w.isHidden()]
        need = (sum(max(w.minimumSizeHint().width(), least)
                    for w, least in parts)
                + self.box.spacing() * max(0, len(parts) - 1))
        stacked = self.width() < need
        self.box.setDirection(QBoxLayout.TopToBottom if stacked
                              else QBoxLayout.LeftToRight)
        for widget, stretch, _least in self._parts:
            # Stacked, a button keeps its own width; what stretches fills.
            self.box.setAlignment(widget, Qt.AlignLeft if stacked and not stretch
                                  else Qt.Alignment())

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._arrange()

    def event(self, event) -> bool:
        # A part shown, hidden or relabelled changes what the row needs.
        handled = super().event(event)
        if event.type() == event.Type.LayoutRequest:
            self._arrange()
        return handled
