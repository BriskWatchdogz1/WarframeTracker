"""A button whose label breaks into lines where its place is narrow.

Qt draws a button's label on one line, so a heading that is a button ("Spare
parts — 4580 ducats from ...") holds its page wider than a narrow window, and
whatever stands at the right of the page goes out of sight.
"""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QPushButton, QSizePolicy

from ui import theme


class WrapButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self._full = text
        # A button's own policy never goes below its whole label.
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

    def setText(self, text: str) -> None:  # noqa: N802 - Qt override
        self._full = text
        super().setText(text)
        self._break()

    def _around(self) -> int:
        """The width the button takes beside its label."""
        metrics = self.fontMetrics()
        widest = max(metrics.horizontalAdvance(line)
                     for line in self.text().split("\n"))
        return max(0, super().sizeHint().width() - widest)

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        return QSize(self._around()
                     + self.fontMetrics().horizontalAdvance(self._full),
                     super().sizeHint().height())

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        # Never narrower than its longest word, which does not break; a short
        # label is never held wider than it is.
        metrics = self.fontMetrics()
        word = max(metrics.horizontalAdvance(w) for w in self._full.split(" "))
        least = max(theme.px(6), self._around() + word)
        return QSize(min(least, self.sizeHint().width()),
                     super().minimumSizeHint().height())

    def resizeEvent(self, event):  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._break()

    def _break(self) -> None:
        room = self.width() - self._around()
        metrics = self.fontMetrics()
        lines = [""]
        for word in self._full.split(" "):
            longer = f"{lines[-1]} {word}".strip()
            if lines[-1] and metrics.horizontalAdvance(longer) > room:
                lines.append(word)
            else:
                lines[-1] = longer
        text = "\n".join(lines)
        if text != self.text():
            super().setText(text)
            self.updateGeometry()
